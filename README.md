# Red Hat Documentation URL List Generator

## Purpose

This tool generates a simple list of HTML-single documentation URLs from Red Hat product documentation sites. The HTML-single format provides complete, self-contained documentation pages that are ideal for importing into AI tools like NotebookLM, ChatGPT, or other document processing systems.

## Why This Exists

Red Hat documentation is often scattered across multiple pages and sections. The HTML-single format consolidates entire documentation sections into single files, making them perfect for:

- **AI Tool Import**: Import complete documentation sections into NotebookLM, ChatGPT, or similar tools
- **Offline Reading**: Self-contained pages with all styling and content included
- **Document Processing**: Single files are easier to process than multiple linked pages
- **Research**: Complete sections without navigation overhead

## Usage

### Basic Usage

```bash
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/"
```

### Examples

**Ansible Automation Platform 2.6:**
```bash
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/"
```

**Ansible Automation Platform 2.5:**
```bash
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.5/"
```

**OpenShift Container Platform:**
```bash
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/openshift_container_platform/4.15/"
```

## Output

The script outputs URLs to stdout, one URL per line:

```bash
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/" > urls.txt
```

Output example:
```
https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/html-single/access_management_and_authentication/index
https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/html-single/ansible_automation_platform_migration/index
https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/html-single/automation_execution_api_overview/index
...
```

## Requirements

- Python 3.x
- requests
- beautifulsoup4

## How It Works

1. Takes a Red Hat documentation base URL as input
2. Tests common documentation section patterns to find HTML-single pages
3. Generates a simple text file with one URL per line

