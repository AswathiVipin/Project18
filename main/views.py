from django.shortcuts import render

from .forms import ContactForm

 

def contact_view(request):

   if request.method == "POST":

       form = ContactForm(request.POST)

       if form.is_valid():

           print(form.cleaned_data)  # validated data

   else:

       form = ContactForm()

 

   return render(request, "contact.html", {"form": form})