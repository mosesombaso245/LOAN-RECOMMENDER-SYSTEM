applicant_name=str(input("enter your name"))
fuliza_limit=int(input("enter your limit"))
monthly_salary=float(input("enter your monthly_salary"))
CRB_status=str(input("enter your status(listed/ not listed)"))

if fuliza_limit<0 or monthly_salary<0:
    print("you are not eligible")
    exit()


if fuliza_limit>10000 and monthly_salary>50000:
    loan_category="platinum loan"    
    maximum_loan=1000000
    remarks="excellent borrower"
elif fuliza_limit>=5000 and monthly_salary>=30000:
    loan_category="Gold loan"
    maximum_loan= 500000
    remarks="Reliable borrower"  
elif fuliza_limit<5000 and monthly_salary<30000:
    loan_category="silver loan"  
    maximum_loan=100000
    remarks="fair borrower"   
else:
    print("CRB issues detected")  

print(f"applicant name{applicant_name}")      
print(f"fuliza limit{fuliza_limit}")
print(f"monthly salary{monthly_salary}")
print(f"CRB status{CRB_status}")
print(f"loan category{loan_category}")
print(f"maximum loan{maximum_loan}")
print(f"remarks{remarks}")