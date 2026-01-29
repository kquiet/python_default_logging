# Logging setup
from default_logging import configure_logging
configure_logging()

# Set up OpenTelemetry tracing
from opentelemetry import trace
tracer = trace.get_tracer(__name__)

# Set up logger
import logging
logger = logging.getLogger(__name__)

def main():
    with tracer.start_as_current_span("test-span"):
        logger.info("Hello with OpenTelemetry trace context!")

if __name__ == "__main__":
    main()