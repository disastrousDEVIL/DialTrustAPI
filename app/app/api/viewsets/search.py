from enum import unique
from rest_framework.response import Response
from app.models.user import User
from app.models.contact import Contact
from django.db.models import Q, Value
from app.serializers import output
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.authentication import JWTAuthentication
from difflib import SequenceMatcher
from app.models.scam import ScamRecord
from rest_framework import status
from rest_framework.pagination import PageNumberPagination


def get_query_type(query):
    query_type_map = {
        'phone_number': lambda q: q[0].isdigit(),
        'name': lambda q: not q[0].isdigit()
    }
    try:
        for query_type, condition in query_type_map.items():
            if condition(query):
                return query_type
    except Exception:
        return None

class SearchPagination(PageNumberPagination):
    page_size = 10                      # default items per page
    page_size_query_param = 'page_size' # allow client override (?page_size=20)
    max_page_size = 50                  # safety cap


class SearchView(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)
    output_serializer_class = output.SearchOutputSerializer

    def get(self, request):
        query = request.query_params.get('q', '').strip()
        if not query:
            return Response({'error': 'Search query is required.'}, status=400)
        search_type = get_query_type(query)
        results = []
        
        if search_type == 'phone_number':
            user_matches = list(User.objects.filter(phone_number=query))
            contact_matches = list(Contact.objects.filter(phone_number=query))
            results = user_matches + contact_matches

        # Searching by name (partial + fuzzy match)
        elif search_type in ['name', 'full_name']:
            contacts = list(Contact.objects.filter(
                Q(first_name__icontains=query) | Q(last_name__icontains=query)
            ))
            users = list(User.objects.filter(
                Q(first_name__icontains=query) | Q(last_name__icontains=query)
            ))

            # Fuzzy similarity ratio (> 0.6 to include near matches)
            def similarity_score(a, b):
                return SequenceMatcher(None, a.lower(), b.lower()).ratio()

            scored_results = []
            for obj in users + contacts:
                name = f"{obj.first_name} {obj.last_name}".strip()
                score = similarity_score(name, query)
                if score > 0.3:  # keep fuzzy matches
                    scored_results.append((score, obj))

            # Sort by similarity descending
            scored_results.sort(key=lambda x: x[0], reverse=True)
            results = [obj for _, obj in scored_results]

        # Fallback if nothing found
        if not results:
            return Response({
                "count": 0,
                "results": []
            }, status=200)


        # ----- Deduplicate results -----
        seen = set()
        unique_results = []
        for obj in results:
            if obj.id not in seen:
                unique_results.append(obj)
                seen.add(obj.id)

        # ----- Add spam metadata -----
        total_spam_reports = ScamRecord.objects.count() or 1
        for obj in unique_results:
            spam_count = ScamRecord.objects.filter(phone_number=obj.phone_number).count()
            spam_likelihood = round(spam_count / total_spam_reports, 2)
            setattr(obj, "spam_reports", spam_count)
            setattr(obj, "spam_likelihood", spam_likelihood)

        # ----- Apply pagination -----
        paginator = SearchPagination()
        page = paginator.paginate_queryset(unique_results, request)
        serializer = self.output_serializer_class(page, many=True)
        return paginator.get_paginated_response(serializer.data)
        

class SearchDetailsView(APIView):
    permission_classes = (IsAuthenticated,)
    authentication_classes = (JWTAuthentication,)
    output_user_serializer_class = output.SearchDetailsUserOutputSerializer
    output_contact_serializer_class = output.ContactOutputSerializer

    def get(self, request, id):
        # Try to fetch as User first
        obj = User.objects.filter(id=id).first()
        obj_type = 'user' if obj else 'contact'

        # If not a registered user, check Contact table
        if not obj:
            obj = Contact.objects.filter(id=id).first()

        # Handle invalid ID
        if not obj:
            return Response(
                {"error": "No record found for this ID."},
                status=status.HTTP_404_NOT_FOUND
            )

        # Hide email if user belongs to the requester's contact list
        if obj_type == 'user':
            is_contact_of_user = obj.created_contacts.filter(created_by=request.user).exists()
            if is_contact_of_user:
                obj.email = None

        # Calculate spam stats
        spam_reports = ScamRecord.objects.filter(phone_number=obj.phone_number).count()
        total_spams = ScamRecord.objects.count() or 1
        spam_likelihood = round(spam_reports / total_spams, 2)

        # Dynamically attach to object for serialization
        setattr(obj, "spam_reports", spam_reports)
        setattr(obj, "spam_likelihood", spam_likelihood)

        # Pick serializer based on object type
        if obj_type == 'user':
            serializer = self.output_user_serializer_class(obj)
        else:
            serializer = self.output_contact_serializer_class(obj)

        # Add spam_likelihood explicitly to the final JSON
        data = serializer.data
        data["spam_likelihood"] = spam_likelihood

        return Response(data, status=status.HTTP_200_OK)
