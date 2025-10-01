#!/usr/bin/env python3
"""
Script to create a simple list of URLs for all HTML-single documentation pages.
Generates just the URLs, nothing else.

Usage:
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
        """Discover HTML-single sections by testing common patterns"""
        logger.info("Discovering HTML-single sections...")
        
        # All available HTML-single sections for Ansible Automation Platform
        potential_sections = [
            'access_management_and_authentication',
            'ansible_automation_platform_migration',
            'automation_execution_api_overview',
            'automation_mesh_for_vm_environments',
            'backup_and_recovery_for_operator_environments',
            'configuration_as_code',
            'creating_and_using_execution_environments',
            'developing_automation_content',
            'getting_started_with_playbooks',
            'hardening_and_compliance',
            'installing_on_openshift_container_platform',
            'managing_automation_content',
            'managing_device_fleets_with_the_red_hat_edge_manager',
            'operating_ansible_automation_platform',
            'release_notes',
            'rpm_installation',
            'rpm_upgrade',
            'troubleshooting_ansible_automation_platform',
            'using_ansible_development_workspaces_for_automation_content_development',
            'using_automation_analytics',
            'using_automation_decisions',
            'using_automation_execution'
        ]
        
        found_sections = []
        
        # Test each potential section
        for section in potential_sections:
            test_url = f"{self.base_url}html-single/{section}/index"
            try:
                response = self.session.head(test_url, timeout=10)
                if response.status_code == 200:
                    found_sections.append(section)
                    logger.debug(f"Found section: {section}")
            except requests.RequestException:
                pass
        
        logger.info(f"Found {len(found_sections)} HTML-single sections")
        return found_sections
    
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
        print("Example: python3 create_simple_url_list.py \"https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/\"")
        sys.exit(1)
    
    base_url = sys.argv[1]
    generator = SimpleURLListGenerator(base_url)
    generator.create_simple_url_list()

if __name__ == "__main__":
    main()
