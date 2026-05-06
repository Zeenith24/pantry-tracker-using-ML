# bot.py
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

# --- LINKING HAPPENS HERE ---
# This imports the function from File 1
from automate import order_item 

app = Flask(__name__)

@app.route("/whatsapp", methods=['POST'])
def whatsapp_reply():
    # 1. Get the message
    incoming_msg = request.values.get('Body', '').lower()
    print(f"📩 Message Received: {incoming_msg}")
    
    resp = MessagingResponse()
    msg = resp.message()
    
    # 2. Check for "Approve"
    if 'approve' in incoming_msg:
        try:
            # Splits "approve nutella" into just "nutella"
            item_to_order = incoming_msg.split('approve')[1].strip()
            
            if item_to_order:
                msg.body(f"👍 Received. Starting automation for '{item_to_order}'...")
                
                # --- CALL THE LINKED FUNCTION ---
                success = order_item(item_to_order)
                
                if success:
                    print("Order sequence finished.")
                else:
                    msg.body("❌ Automation failed. Check the server console.")
            else:
                msg.body("⚠️ Please specify the item name. (e.g., 'Approve Nutella')")
                
        except Exception as e:
            msg.body(f"❌ Error: {str(e)}")
            
    elif 'hello' in incoming_msg:
        msg.body("ShelfSight Bot is Online! 🟢")
        
    else:
        msg.body("I didn't understand. Reply 'APPROVE [Item Name]' to order.")

    return str(resp)

if __name__ == "__main__":
    app.run(debug=True, port=5000)