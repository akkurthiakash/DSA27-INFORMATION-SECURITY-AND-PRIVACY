controls = {
    "Phishing": ["Email filtering", "Mail log review", "Reset password"],
    "Ransomware": ["Patching", "Use EDR", "Restore backup"],
    "SQL injection": ["Input validation", "WAF alerts", "Fix code"]
}

threats = ["Ransomware", "Phishing", "Zero-day exploit"]

for t in threats:
    print("\nThreat:", t)
    if t in controls:
        print("Preventive:", controls[t][0])
        print("Detective:", controls[t][1])
        print("Corrective:", controls[t][2])
    else:
        print("No controls found")
