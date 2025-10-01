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

### Important: Output Redirection

The script outputs URLs to **stdout** and progress information to **stderr**. This means you should redirect stdout to capture the URLs:

```bash
# URLs go to file, progress shows in terminal
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/" > urls.txt

# URLs go to file, progress goes to separate log file
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/" > urls.txt 2> progress.log

# Everything goes to one file (URLs + progress mixed)
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/" > everything.txt 2>&1
```

### Examples

**Red Hat OpenShift Service on AWS (ROSA):**
```bash
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/" > rosa_urls.txt
```

**Ansible Automation Platform 2.6:**
```bash
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/" > ansible_urls.txt
```

**OpenShift Container Platform:**
```bash
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/openshift_container_platform/4.15/" > ocp_urls.txt
```

## Output

The script outputs URLs to stdout, one URL per line. Progress information is logged to stderr:

```bash
python3 create_simple_url_list.py "https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/" > urls.txt
```

**URLs output (stdout):**
```
https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/html-single/architecture/index
https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/html-single/rosa_cli/index
https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/html-single/operators/index
...
```

**Progress output (stderr):**
```
2025-10-01 08:41:16,995 - INFO - Creating simple URL list for: https://docs.redhat.com/en/documentation/red_hat_openshift_service_on_aws_classic_architecture/4/
2025-10-01 08:41:16,995 - INFO - Discovering HTML-single sections...
2025-10-01 08:41:17,113 - INFO - Found 42 /html/ sections: [...]
2025-10-01 08:41:17,113 - INFO - Checking section 1/42: pipelines
2025-10-01 08:41:17,151 - INFO - ✓ Found html-single version for: pipelines
2025-10-01 08:41:17,151 - INFO - Checking section 2/42: whats_new
...
```

## Requirements

- Python 3.x
- requests
- beautifulsoup4

## How It Works

1. Takes a Red Hat documentation base URL as input
2. Parses the main index page to discover all available `/html/` documentation sections
3. Tests each discovered section to check if it has an `html-single` version available
4. Generates a simple text file with one URL per line for all available HTML-single pages

The script dynamically discovers sections rather than using hardcoded lists, making it work with any Red Hat documentation that follows the standard structure.

