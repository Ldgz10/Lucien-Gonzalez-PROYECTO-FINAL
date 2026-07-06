import logging
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/execution.log",
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(name)s - %(messaege)s',

)

logger = logging.getLogger(__name__)