import os
import re
import logging
import asyncio
from playwright.async_api import async_playwright
from urllib.parse import urljoin, urlparse

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# List of target URLs provided by the user
TARGET_URLS = {
    # Engineering
    "JEE_Main": "https://www.mathongo.com/iit-jee/jee-main-previous-year-question-paper",
    "JEE_Advanced": "https://jeeadv.ac.in/archive.html",
    "BITSAT": "https://www.collegebatch.com/exams/bitsat-important-downloads",
    "VITEEE": "https://www.collegebatch.com/exams/viteee-important-downloads",
    "SRMJEEE": "https://www.collegebatch.com/exams/srmjeee-important-downloads",
    "COMEDK": "https://www.collegebatch.com/exams/comedk-uget-important-downloads",
    "IISER": "https://www.selfstudys.com/books/iiser-previous-year-paper",
    "CUET": "https://collegedunia.com/exams/cuet/question-paper",
    "ISI": "https://collegedunia.com/exams/isi-admission-test/practice-papers",
    "CMI": "https://admission.aglasem.com/cmi-previous-year-question-papers/",
    
    # Medical
    "NEET": "https://www.selfstudys.com/books/neet-previous-year-paper",
    
    # Law/Mgt
    "CLAT": "https://www.drishtijudiciary.com/downloads/clat-previous-year-question-paper",
    "AILET": "https://collegedunia.com/exams/ailet/practice-papers",
    "IPMAT": "https://collegedunia.com/exams/ipmat/question-paper",
    
    # Govt/Defence
    "UPSC": "https://pwonlyias.com/upsc-question-paper-pdf-download/",
    "NDA": "https://www.careerpower.in/nda-previous-year-question-paper.html",
    "CDS": "https://www.careerpower.in/cds-previous-year-question-paper.html",
    "AFCAT": "https://www.careerpower.in/afcat-previous-year-paper.html",
    "IBPS_PO": "https://www.pw.live/banking/exams/ibps-po-previous-year-question-paper",
    "SSC_CGL": "https://www.careerpower.in/ssc-cgl-previous-year-question-paper.html",
    
    # Boards
    "CBSE_10": "https://www.selfstudys.com/books/cbse-prev-paper/english/class-10th",
    "ISC_12": "https://sheetdigest.com/isc-class-12-previous-year-question-pyqs-papers-official-pdf-download/",
    "ICSE": "https://www.selfstudys.com/books/cisce-previous-year-question-paper",
    "NIOS": "https://www.selfstudys.com/state-wise/nios/previous-year-papers",
    "Maharashtra_12": "https://www.maharashtrastudy.com/maharashtra-board-class-12.html",
    "UP_Board_12": "https://www.upboardonline.com/up-board-class-12.html",
    "Bihar_Board_12": "https://www.bsebstudy.com/bihar-board-class-12.html",
    "TN_Board_12": "https://www.selfstudys.com/books/tamilnadu/state-books/class-12th/latest/28318",
}

class BulkDownloader:
    def __init__(self, output_base="data/raw/pyqs"):
        self.output_base = output_base
        if not os.path.exists(output_base):
            os.makedirs(output_base)

    async def download_file(self, page, url, save_path):
        try:
            # For direct PDF links
            response = await page.request.get(url)
            if response.status == 200:
                with open(save_path, 'wb') as f:
                    f.write(await response.body())
                logger.info(f"Downloaded: {save_path}")
                return True
        except Exception as e:
            logger.error(f"Failed to download {url}: {e}")
        return False

    async def scan_and_download(self, browser, exam_name, url):
        # Create exam directory
        exam_dir = os.path.join(self.output_base, exam_name)
        if not os.path.exists(exam_dir):
            os.makedirs(exam_dir)
            
        page = await browser.new_page()
        logger.info(f"Scanning {exam_name} at {url}")
        
        try:
            await page.goto(url, timeout=60000)
            # Heuristic: Find links that likely point to PDFs
            # 1. Check href ending in .pdf
            # 2. Check download attribute
            # 3. Check text containing "Download" or "Paper" or Years
            
            links = await page.evaluate('''() => {
                return Array.from(document.querySelectorAll('a')).map(a => ({
                    text: a.innerText,
                    href: a.href
                }))
            }''')
            
            count = 0
            for link in links:
                href = link['href']
                text = link['text'].lower()
                
                # Filter Logic
                is_pdf = href.lower().endswith('.pdf')
                is_relevant_text = any(x in text for x in ['question paper', 'download', 'previous year', '2024', '2023', '2022'])
                
                # Explicit exclusions to avoid junk
                if any(x in href for x in ['facebook', 'twitter', 'login', 'signup', 'ads']):
                    continue

                if is_pdf or (is_relevant_text and 'drive.google.com' in href) or (is_relevant_text and 'download' in href):
                    filename = os.path.basename(urlparse(href).path)
                    if not filename.endswith('.pdf'):
                        filename = f"{exam_name}_{count}.pdf"
                    else:
                        # Clean filename
                        filename = re.sub(r'[\\/*?:"<>|]', "", filename)

                    save_path = os.path.join(exam_dir, filename)
                    
                    if not os.path.exists(save_path):
                        logger.info(f"Found candidate: {text[:30]}... -> {href}")
                        # Limit to 5 papers per exam for now to avoid spamming/blocking
                        if count < 5:
                            if await self.download_file(page, href, save_path):
                                count += 1
            
            if count == 0:
                logger.warning(f"No obvious PDFs found for {exam_name}. Site might require deeper interaction.")
                
        except Exception as e:
            logger.error(f"Error scanning {exam_name}: {e}")
        finally:
            await page.close()

    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            
            # Run tasks sequentially to avoid overwhelming bandwidth/cpu
            for exam, url in TARGET_URLS.items():
                await self.scan_and_download(browser, exam, url)
                
            await browser.close()

if __name__ == "__main__":
    downloader = BulkDownloader()
    asyncio.run(downloader.run())
