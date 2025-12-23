import time
import logging
import argparse

from service_loader import load_services
from service_state import ServiceStatus
from config import CHECK_INTERVAL

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("homelab-core")


def init_services():
    services = load_services()
    for service in services:
        service["status"] = ServiceStatus.STOPPED
        service["restarts"] = 0
    return services

def daemon_loop(services):
    while True:
        logger.info("---- daemon tick ----")

        for service in services:
            print(
                f"{service['name']} | "
                f"status={service['status'].value} | "
                f"restarts={service['restarts']}"
            )

        time.sleep(CHECK_INTERVAL)

def main():
    args = parse_args()

    if args.debug:
        logger.setLevel(logging.DEBUG)
        logger.debug("Debug mode is on")

    services = init_services()
    logger.info("Loaded %d services", len(services))
    daemon_loop(services)

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--debug", action="store_true")
    return parser.parse_args()


if __name__ == "__main__":
    main()