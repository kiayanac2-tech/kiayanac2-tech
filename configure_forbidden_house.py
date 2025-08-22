#!/usr/bin/env python3
"""
Configure Forbidden House app with your Firebase keys and Stripe Payment Links.

Usage:
  python configure_forbidden_house.py /path/to/kiayanac2-tech
"""
import os, sys, io

FIREBASE_TEMPLATE = """export default {
  apiKey: "%(apiKey)s",
  authDomain: "%(authDomain)s",
  projectId: "%(projectId)s",
  storageBucket: "%(storageBucket)s",
  messagingSenderId: "%(messagingSenderId)s",
  appId: "%(appId)s",
};
"""

LINKS_TEMPLATE = """export const PAYMENT_LINKS = {
  booth_monthly_default: "%(booth)s",
  studio_hourly_default: "%(studio)s",
  event_ticket_default: "%(ticket)s",
};
"""

def prompt(label, default=""):
  val = input(f"{label}{' ['+default+']' if default else ''}: ").strip()
  return val or default

def main(out_dir):
  if not os.path.isdir(out_dir):
    print("❌ Folder not found:", out_dir)
    sys.exit(1)

  # Firebase
  print("\n=== Firebase Web Config ===")
  apiKey = prompt("apiKey")
  authDomain = prompt("authDomain (e.g., yourapp.firebaseapp.com)")
  projectId = prompt("projectId")
  storageBucket = prompt("storageBucket (e.g., yourapp.appspot.com)")
  messagingSenderId = prompt("messagingSenderId")
  appId = prompt("appId")

  firebase_js = FIREBASE_TEMPLATE % {
    "apiKey": apiKey, "authDomain": authDomain, "projectId": projectId,
    "storageBucket": storageBucket, "messagingSenderId": messagingSenderId, "appId": appId
  }

  fb_path = os.path.join(out_dir, "src", "lib", "firebaseConfig.js")
  os.makedirs(os.path.dirname(fb_path), exist_ok=True)
  with io.open(fb_path, "w", encoding="utf-8") as f:
    f.write(firebase_js)
  print("✅ Wrote", fb_path)

  # Stripe Payment Links
  print("\n=== Stripe Payment Links (use full https://pay.stripe.com/link/...) ===")
  booth = prompt("Booth Monthly link", "https://pay.stripe.com/link/REPLACE-BOOTH")
  studio = prompt("Studio Hourly link", "https://pay.stripe.com/link/REPLACE-STUDIO")
  ticket = prompt("Event Ticket link", "https://pay.stripe.com/link/REPLACE-TICKET")

  links_js = LINKS_TEMPLATE % {"booth": booth, "studio": studio, "ticket": ticket}
  links_path = os.path.join(out_dir, "src", "lib", "links.js")
  with io.open(links_path, "w", encoding="utf-8") as f:
    f.write(links_js)
  print("✅ Wrote", links_path)

  print("\nAll set! Next steps:")
  print(f"  cd {out_dir}")
  print("  npm i")
  print("  npx expo install expo-barcode-scanner")
  print("  npm start")
  print("\n(You can re-run this script any time to replace keys/links.)")

if __name__ == "__main__":
  if len(sys.argv) < 2:
    print("Usage: python configure_forbidden_house.py /path/to/kiayanac2-tech")
    sys.exit(1)
  main(sys.argv[1])
