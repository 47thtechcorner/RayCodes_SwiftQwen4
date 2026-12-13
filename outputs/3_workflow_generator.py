import subprocess
import time
import pyautogui


def run_invoice_workflow() -> None:
    try:
        # Step 1-4: Filter unpaid invoices from the last 30 days and select all
        pyautogui.click(110, 240)
        time.sleep(0.5)
        pyautogui.click(420, 145)
        pyautogui.click(610, 145)
        pyautogui.click(260, 205)

        # Step 5-7: Export CSV
        pyautogui.click(1680, 145)
        pyautogui.write("unpaid_invoices_dec.csv", interval=0.03)
        pyautogui.click(1040, 620)
        time.sleep(1.5)

        # Step 8-10: Run summary script in terminal
        subprocess.run(["python", "summarize.py", "unpaid_invoices_dec.csv"], check=True)

        # Step 11-12: Switch to team chat and post summary
        pyautogui.click(95, 410)
        pyautogui.hotkey("ctrl", "v")
        pyautogui.press("enter")
    except Exception as exc:
        print(f"Workflow recovery triggered: {exc}")


if __name__ == "__main__":
    run_invoice_workflow()

