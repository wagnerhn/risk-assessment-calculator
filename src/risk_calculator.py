print("Risk Assessment Calculator")
print("--------------------------")

impact = int(input("Enter impact (1-5): "))
likelihood = int(input("Enter likelihood (1-5): "))

risk_score = impact * likelihood

print("\nRisk Score:", risk_score)

if risk_score <= 4:
    print("Risk Level: Low")
elif risk_score <= 9:
    print("Risk Level: Medium")
elif risk_score <= 16:
    print("Risk Level: High")
else:
    print("Risk Level: Critical")