import logging
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter

logger = logging.getLogger(__name__)

class DebugSocialAccountAdapter(DefaultSocialAccountAdapter):
    def on_authentication_error(self, request, provider, error=None, exception=None, extra_context=None):
        logger.warning(
            "Allauth authentication error (provider=%s, error=%s, exception=%r)",
            provider,
            error,
            exception,
        )
        if hasattr(exception, 'response') and exception.response is not None:
            try:
                logger.debug(
                    "Allauth error response (status=%s): %s",
                    exception.response.status_code,
                    exception.response.text,
                )
            except Exception as e:
                logger.debug("Could not read allauth error response: %s", e)
        super().on_authentication_error(request, provider, error, exception, extra_context)
