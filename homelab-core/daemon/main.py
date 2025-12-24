import time
import logging
import argparse

from service_loader import load_services
from service_state import ServiceStatus
from config import CHECK_INTERVAL
from state_manager import load_state, save_state


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("homelab-core")


def init_services():
    services = load_services()
    saved_state = load_state()

    for service in services:
        name = service["name"]

        if name in saved_state:
            service["status"] = ServiceStatus(saved_state[name]["status"])
            service["restarts"] = saved_state[name]["restarts"]
        else:
            service["status"] = ServiceStatus.STOPPED
            service["restarts"] = 0

    return services

def daemon_loop(services):
    while True:
        logger.info("---- daemon tick ----")

        state = {}

        for service in services:
            logger.info(
                "%s | status=%s | restarts=%s",
                service["name"],
                service["status"].value,
                service["restarts"]
            )

            state[service["name"]] = {
                "status": service["status"].value,
                "restarts": service["restarts"]
            }

        save_state(state)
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