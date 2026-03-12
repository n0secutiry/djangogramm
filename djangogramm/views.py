from django.shortcuts import redirect

def custom_404_redirect(request, exception=None):
    return redirect('feed_view')