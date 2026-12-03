from django.http import HttpResponse
from Article_app.models import Article

# Create your views here.
def recent_django_articles(request):
    filtered_articles = Article.objects.filter(title__contains='django', published_at__date__gt="2024-01-01")
    result = ""
    for article in filtered_articles:
        result += str(article) + "\n"
    return HttpResponse(result, content_type="text/plain")
