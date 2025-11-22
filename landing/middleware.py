# from .logging_utils import log_request_to_elasticsearch
#
# class RequestLoggingMiddleware:
#     def __init__(self, get_response):
#         self.get_response = get_response
#
#     def __call__(self, request):
#         response = self.get_response(request)
#
#         log_data = {
#             'ip': self.get_client_ip(request),
#             'user_agent': request.META.get('HTTP_USER_AGENT', ''),
#             'method': request.method,
#             'path': request.path,
#             'status_code': response.status_code,
#             'query_params': dict(request.GET),
#         }
#         log_request_to_elasticsearch(log_data)
#
#         return response
#
#     def get_client_ip(self, request):
#         x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
#         if x_forwarded_for:
#             ip = x_forwarded_for.split(',')[0].strip()
#         else:
#             ip = request.META.get('REMOTE_ADDR')
#         return ip

from django.utils.deprecation import MiddlewareMixin
from .logging_utils import log_request


class MongoLoggingMiddleware(MiddlewareMixin):

    def __call__(self, request):
        log_request(request)
        response = self.get_response(request)
        return response
