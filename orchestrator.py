import subprocess
import sys
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

#Define the jobs
jobs = [
    "jobs/job1_ingest.py",
    "jobs/job2_transform.py",
    "jobs/job3_aggregate.py"
]

for job in jobs:
    logger.info("Running %s", job)
    result = subprocess.run([sys.executable, job])
    
    if result.returncode != 0:
        logger.error("Pipeline failed at %s", job)
        break
else:
    logger.info("Pipeline executed successfully")