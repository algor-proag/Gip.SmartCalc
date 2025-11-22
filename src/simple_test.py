# Simple test to verify multiplication logic
input_str = "10*20="

if '*' in input_str and '=' in input_str:
    parts = input_str.split('*')
    operand1 = int(parts[0])
    operand2 = int(parts[1].split('=')[0])
    t = operand1 * operand2
    print(f"Input: {input_str}")
    print(f"Operand 1: {operand1}")
    print(f"Operand 2: {operand2}")
    print(f"Result: {t}")
else:
    print('неверный формат')

# Test another example
print("\n--- Test 2 ---")
input_str2 = "7*8="
if '*' in input_str2 and '=' in input_str2:
    parts = input_str2.split('*')
    operand1 = int(parts[0])
    operand2 = int(parts[1].split('=')[0])
    t = operand1 * operand2
    print(f"Input: {input_str2}")
    print(f"Result: {t}")
