from django.http import JsonResponse

def success_response(request):
    # A very simple view that would reply to the website saying the message was saved
    response_data = {
        "status": "success",
        "message": "Thank you! Your message has been received."
    }
    return JsonResponse(response_data)
