#First we define NPV & IRR 

def calculate_npv(inv, flows, rate):
    total_pv = 0
    for i, amt in enumerate(flows, start=1):
        total_pv += amt / (1 + rate)**i
    return total_pv - abs(inv)

def calculate_irr(inv, flows):
    low = -1.0
    high = 1.0
    for i in range(100):
        mid = (low + high) / 2
        test_npv = calculate_npv(inv, flows, mid)
        if test_npv > 0:
            low = mid
        else:
            high = mid
    return mid 

def calculate_pi(inv, flows, rate):
    pv_inflows = 0
    for i, amt in enumerate(flows, start=1):
        pv_inflows += amt / (1 + rate)**i
    return pv_inflows / abs(inv)

def calculate_payback(inv, flows):
    cumulative_cashflow = 0
    inv = abs(inv)
    for i, amt in enumerate(flows, start=1):
        cumulative_cashflow += amt
        if cumulative_cashflow >= inv:
            previous_cf = cumulative_cashflow - amt
            remaining = inv - previous_cf
            payback = (i - 1) + (remaining / amt)
            return payback
    return None

# Main Program Logic 

investment = float(input('Enter the initial investment: '))
years = int(input('Enter the timeperiod in years: '))
cashflows = []

for i in range(1, years + 1):
    val = float(input(f"Enter the cashflow for year {i}: "))
    cashflows.append(val)

print("\n" + "="*30)
print("FINANCIAL CALCULATOR MENU")
print("="*30)  
print("\n1. NPV | 2. IRR | 3. Both NPV & IRR | 4. PI | 5. Payback Period")
choice = input("Choice: ")

#Calling the Functions

if choice == '1' or choice == '3':
    r = float(input('Enter discount rate: '))
    npv = calculate_npv(investment, cashflows, r)
    print(f"NPV: {npv:,.2f}")
    if npv > 0:
        print(f"Project is profitable!")
    elif npv == 0:
        print(f"Project is at break-even!")
    else:
        print(f"Project is in loss!")
        
if choice == '2' or choice == '3':
    irr = calculate_irr(investment, cashflows)
    print(f"IRR: {irr*100:.2f}%")
    hurdle_rate = float(input('Enter your required rate of return (e.g: 0.10): '))
    if irr > hurdle_rate:
        print(f"Accept the project as IRR exceeds the hurdle rate!")
    elif abs(irr == hurdle_rate):
        print(f"IRR is equal to the hurdle rate")
    else:
        print(f"Reject the project as IRR is less than the hurdle rate!")
        
if choice == '4':
    r = float(input('Enter discount rate: '))
    pi = calculate_pi(investment, cashflows, r)
    print(f"Profitability Index: {pi:.2f}")
    if pi > 1:
        print("Accept: PI is greater than 1")
    else:
        print("Reject: PI is less than 1")

if choice == '5':
    pb = calculate_payback(investment, cashflows)
    if pb:
        print(f"Payback Period: {pb:.2f} years")
    else:
        print("Investment is not recovered within the given cashflows.")