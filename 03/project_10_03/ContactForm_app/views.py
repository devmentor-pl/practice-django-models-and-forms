from django.shortcuts import render
from django.http import HttpResponse
from ContactForm_app.forms import ContactForm

# Create your views here.
def contact_view(request):
    if request.method == "GET":
        return render(
            request, "ContactForm_app/contact.html",
            {'form': ContactForm()} 
        )
    elif request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            return HttpResponse("Dziękujemy za wiadomość!")
        else:
            return render(
                request, "ContactForm_app/contact.html",
                {'form': form}
            )

