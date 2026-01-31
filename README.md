# Check_MK special agent for NUT integration

This plugin adds a new service to the check_mk server (in the "HTTP, TCP, email, ..." area) to integrate NUT services.  
It does not require a agent, the check runs on the server itself.

# Installation

1. Copy *src/* files to **/omd/sites/cmk/local/lib/python3/cmk_addons/plugins/nut**
2. Restart apache (```omd restart apache```)