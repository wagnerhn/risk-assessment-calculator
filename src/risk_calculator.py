print("Risk Assessment Calculator")
print("--------------------------")

print("\nImpact scale:")
print("1 - Minimal")
print("2 - Low")
print("3 - Moderate")
print("4 - High")
print("5 - Critical")

impact = int(input("\nEnter impact (1-5): "))

print("\nLikelihood scale:")
print("1 - Rare")
print("2 - Unlikely")
print("3 - Possible")
print("4 - Likely")
print("5 - Almost certain")

likelihood = int(input("\nEnter likelihood (1-5): "))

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