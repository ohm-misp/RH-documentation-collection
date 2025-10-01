#!/usr/bin/env python3
"""
Script to create a simple list of URLs for all HTML-single documentation pages.
Generates just the URLs, nothing else.

Usage:
    python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/"
    python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/"
"""

import logging
import sys
import requests
from pathlib import Path
from datetime import datetime
from urllib.parse import urljoin
from bs4 import BeautifulSoup

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class SimpleURLListGenerator:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/') + '/'
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def discover_html_single_sections(self):
        """Discover HTML-single sections by first finding /html/ sections, then checking for html-single versions"""
        logger.info("Discovering HTML-single sections...")
        
        try:
            # Get the main index page
            response = self.session.get(self.base_url, timeout=30)
            response.raise_for_status()
            
            # Parse the HTML to find /html/ links
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Find all links that contain '/html/' (not 'html-single')
            html_links = []
            for link in soup.find_all('a', href=True):
                href = link['href']
                if '/html/' in href and 'html-single' not in href:
                    html_links.append(href)
            
            # Extract section names from the /html/ links
            sections = set()
            for link in html_links:
                # Extract section name from patterns like:
                # /html/section_name/
                # /html/section_name/index
                if '/html/' in link:
                    # Split by /html/ and take the next part
                    parts = link.split('/html/')
                    if len(parts) > 1:
                        section_part = parts[1]
                        # Remove any trailing /index or #anchor parts
                        section_name = section_part.split('/')[0].split('#')[0]
                        if section_name and section_name != 'index':
                            sections.add(section_name)
            
            logger.info(f"Found {len(sections)} /html/ sections: {list(sections)}")
            
            # Now check which of these sections have html-single versions
            html_single_sections = []
            total_sections = len(sections)
            for i, section in enumerate(sections, 1):
                logger.info(f"Checking section {i}/{total_sections}: {section}")
                test_url = f"{self.base_url}html-single/{section}/index"
                try:
                    response = self.session.head(test_url, timeout=10)
                    if response.status_code == 200:
                        html_single_sections.append(section)
                        logger.info(f"✓ Found html-single version for: {section}")
                    else:
                        logger.debug(f"No html-single version for: {section} (status: {response.status_code})")
                except requests.RequestException as e:
                    logger.debug(f"No html-single version for: {section} (error: {e})")
                    pass
            
            logger.info(f"Found {len(html_single_sections)} HTML-single sections: {html_single_sections}")
            return html_single_sections
            
        except requests.RequestException as e:
            logger.error(f"Failed to fetch index page: {e}")
            return []
        except Exception as e:
            logger.error(f"Error parsing index page: {e}")
            return []
    
    def create_simple_url_list(self):
        """Create a simple text file with just the URLs"""
        logger.info(f"Creating simple URL list for: {self.base_url}")
        
        # Discover available sections
        sections = self.discover_html_single_sections()
        
        if not sections:
            logger.warning("No HTML-single sections found!")
            return None
        
        # Create simple list of URLs
        urls = []
        for section in sections:
            url = f"{self.base_url}html-single/{section}/index"
            urls.append(url)
        
        # Write to stdout
        for url in urls:
            print(url)
        
        logger.info(f"Generated {len(urls)} URLs")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 create_simple_url_list.py \"<base_url>\"")
        print("Example: python3 create_simple_url_list.py \"https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/\"")
        sys.exit(1)
    
    base_url = sys.argv[1]
    generator = SimpleURLListGenerator(base_url)
    generator.create_simple_url_list()

if __name__ == "__main__":
    main()
