# # modules/intake.py
# import os
# import base64
# import json
# from pathlib import Path
# from typing import List, Dict
# from email import message_from_bytes

# # Google API libs
# from google.auth.transport.requests import Request
# from google.oauth2.credentials import Credentials
# from google_auth_oauthlib.flow import InstalledAppFlow
# from googleapiclient.discovery import build

# # Scopes: قراءة الرسائل وتعديل تسميات الرسائل
# SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

# CREDENTIALS_FILE = "credentials.json"   # ملف تضعه من Google Cloud Console
# TOKEN_FILE = "token.json"               # يتولد تلقائياً بعد أول تشغيل

# def gmail_authenticate():
#     creds = None
#     if os.path.exists(TOKEN_FILE):
#         creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
#     # إذا الصلاحية منتهية نحاول نعيد تحديثها
#     if creds and creds.expired and creds.refresh_token:
#         creds.refresh(Request())
#     if not creds or not creds.valid:
#         flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
#         creds = flow.run_local_server(port=0)
#         # حفظ التوكن لمرات التشغيل التالية
#         with open(TOKEN_FILE, 'w') as token:
#             token.write(creds.to_json())
#     service = build('gmail', 'v1', credentials=creds)
#     return service

# def _get_message_body(msg_payload) -> str:
#     """
#     استخراج نص الرسالة من payload (يدعم النص العادي وHTML).
#     """
#     if 'parts' in msg_payload:
#         parts = msg_payload['parts']
#         for part in parts:
#             mimeType = part.get('mimeType', '')
#             body = part.get('body', {})
#             data = body.get('data')
#             if data:
#                 text = base64.urlsafe_b64decode(data.encode('ASCII'))
#                 try:
#                     return text.decode('utf-8', errors='ignore')
#                 except:
#                     return text.decode('latin-1', errors='ignore')
#         # لو ما لقينا أجزاء قابلة للقراءة رجع الصغير snippet لاحقاً
#         return ""
#     else:
#         body = msg_payload.get('body', {}).get('data')
#         if body:
#             text = base64.urlsafe_b64decode(body.encode('ASCII'))
#             return text.decode('utf-8', errors='ignore')
#     return ""

# def _parse_headers(headers, name):
#     for h in headers:
#         if h.get('name', '').lower() == name.lower():
#             return h.get('value')
#     return None

# def fetch_new_tickets_from_gmail(max_results: int = 10) -> List[Dict]:
#     """
#     يجلب الرسائل غير المقروءة (is:unread) ويحوّلها لقائمة تذاكر.
#     كل تذكرة: {id, subject, body, sender, timestamp}
#     """
#     service = gmail_authenticate()
#     user_id = 'me'

#     # جلب قائمة الرسائل غير المقروءة
#     results = service.users().messages().list(userId=user_id, q='is:unread', maxResults=max_results).execute()
#     messages = results.get('messages', [])

#     tickets = []
#     for m in messages:
#         msg_id = m['id']
#         msg = service.users().messages().get(userId=user_id, id=msg_id, format='full').execute()
#         payload = msg.get('payload', {})
#         headers = payload.get('headers', [])

#         subject = _parse_headers(headers, 'Subject') or ""
#         sender = _parse_headers(headers, 'From') or ""
#         date = _parse_headers(headers, 'Date') or ""
#         # محاولة استخراج نص الرسالة
#         body = _get_message_body(payload)
#         if not body:
#             # استخدم snippet كبديل
#             body = msg.get('snippet', '')

#         ticket = {
#             "id": msg_id,
#             "subject": subject,
#             "body": body,
#             "sender": sender,
#             "timestamp": date
#         }
#         tickets.append(ticket)

#         # علم الرسالة كمقروءة (أزل label UNREAD)
#         try:
#             service.users().messages().modify(userId=user_id, id=msg_id, body={"removeLabelIds": ["UNREAD"]}).execute()
#         except Exception as e:
#             print("[⚠️] خطأ عند تعديل تسمية الرسالة:", e)

#     print(f"[✅] جلب {len(tickets)} تذكرة من Gmail.")
#     return tickets
