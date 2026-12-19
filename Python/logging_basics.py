import logging
logging.basicConfig(
    filename="expense.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
    )
logging.debug("Debug message")
logging.info("Application started")
logging.warning("Unusual expense detected")
logging.error("Unable to process expense")
logging.critical("Critical application failure")

