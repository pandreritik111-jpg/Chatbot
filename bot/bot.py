from botbuilder.core import ActivityHandler, TurnContext
import os, requests, json
 
AZDO_PAT = os.getenv("AZDO_PAT")
AZDO_ORG = "your-org"
AZDO_PROJECT = "your-project"
AZDO_PIPELINE_ID = 1
 
class TeamsVMBot(ActivityHandler):
    async def on_message_activity(self, turn_context: TurnContext):
        text = turn_context.activity.text.lower()
        if "create vm" in text:
            await turn_context.send_activity("Provide VM name:")
            self.state = "awaiting_vm_name"
        elif getattr(self, "state", None) == "awaiting_vm_name":
            self.vm_name = turn_context.activity.text
            await turn_context.send_activity("Provide private IP (or leave blank for dynamic):")
            self.state = "awaiting_ip"
        elif getattr(self, "state", None) == "awaiting_ip":
            self.private_ip = turn_context.activity.text
            await turn_context.send_activity("Provide admin username:")
            self.state = "awaiting_user"
        elif getattr(self, "state", None) == "awaiting_user":
            self.admin_user = turn_context.activity.text
            await turn_context.send_activity("Provide admin password:")
            self.state = "awaiting_pass"
        elif getattr(self, "state", None) == "awaiting_pass":
            self.admin_pass = turn_context.activity.text
            self.state = None
            await turn_context.send_activity(f"Triggering pipeline for VM `{self.vm_name}`...")
            await self.trigger_pipeline(turn_context)
 
    async def trigger_pipeline(self, turn_context):
        url = f"https://dev.azure.com/{AZDO_ORG}/{AZDO_PROJECT}/_apis/pipelines/{AZDO_PIPELINE_ID}/runs?api-version=7.1-preview.1"
        payload = {
            "resources": {"repositories": {"self": {"refName": "refs/heads/main"}}},
            "templateParameters": {
                "vm_name": self.vm_name,
                "private_ip": self.private_ip,
                "admin_username": self.admin_user,
                "admin_password": self.admin_pass
            }
        }
        headers = {"Content-Type": "application/json", "Authorization": f"Basic {AZDO_PAT}"}
        resp = requests.post(url, headers=headers, data=json.dumps(payload))
        if resp.status_code in [200, 201]:
            await turn_context.send_activity("✅ Pipeline triggered successfully!")
        else:
            await turn_context.send_activity(f"❌ Failed: {resp.text}")
