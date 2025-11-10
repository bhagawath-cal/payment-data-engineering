"""
Payment Data Generator
Generates synthetic payment data for Databricks ETL pipeline
"""

import csv
import json
import random
from datetime import datetime, timedelta

# Simple data generator without external dependencies
class SimpleDataGenerator:
    def __init__(self):
        self.first_names = ['John', 'Jane', 'Michael', 'Sarah', 'David', 'Emily', 'Robert', 
                           'Lisa', 'William', 'Maria', 'James', 'Jennifer', 'Daniel', 'Linda']
        self.last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller',
                          'Davis', 'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Wilson']
        self.cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia',
                      'San Antonio', 'San Diego', 'Dallas', 'San Jose', 'Austin', 'Jacksonville']
        
    def generate_name(self):
        return f"{random.choice(self.first_names)} {random.choice(self.last_names)}"
    
    def generate_email(self, name):
        email_name = name.lower().replace(' ', '.')
        domains = ['gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com']
        return f"{email_name}@{random.choice(domains)}"
    
    def generate_phone(self):
        area = random.randint(200, 999)
        prefix = random.randint(200, 999)
        line = random.randint(1000, 9999)
        return f"({area}) {prefix}-{line}"
    
    def generate_city(self):
        return random.choice(self.cities)

# Configuration
NUM_USERS = 100
NUM_PAYMENTS = 1000
START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2025, 11, 10)

# Payment categories
CATEGORIES = ['Electricity', 'Water', 'Internet', 'Phone', 'Rent', 'Credit Card', 'Insurance', 'Subscription']
PAYMENT_STATUS = ['Paid', 'Pending', 'Overdue', 'Cancelled']
PAYMENT_METHODS = ['Credit Card', 'Debit Card', 'Bank Transfer', 'Cash', 'Digital Wallet']

print("🚀 Starting Payment Data Generation...")
print(f"📊 Generating {NUM_USERS} users and {NUM_PAYMENTS} payments")
print("-" * 60)

# Initialize generator
gen = SimpleDataGenerator()

# Generate users
print("👥 Generating users...")
users = []
for i in range(1, NUM_USERS + 1):
    name = gen.generate_name()
    users.append({
        'user_id': f'USER_{i:04d}',
        'name': name,
        'email': gen.generate_email(name),
        'phone': gen.generate_phone(),
        'city': gen.generate_city()
    })
print(f"✅ Generated {len(users)} users")

# Generate payments
print("💰 Generating payments...")
payments = []
for i in range(1, NUM_PAYMENTS + 1):
    user = random.choice(users)
    
    # Random date between start and end
    days_between = (END_DATE - START_DATE).days
    random_days = random.randint(0, days_between)
    payment_date = START_DATE + timedelta(days=random_days)
    
    # Due date before payment date
    due_date = payment_date - timedelta(days=random.randint(1, 30))
    
    # Calculate if payment is late
    days_late = (payment_date - due_date).days
    is_late = days_late > 0
    
    # Late fee if payment is late
    late_fee = round(random.uniform(5.0, 50.0), 2) if is_late and random.random() > 0.3 else 0
    
    # Status based on days late
    if days_late > 30:
        status = random.choice(['Overdue', 'Cancelled'])
    elif days_late > 0:
        status = random.choice(['Paid', 'Overdue'])
    else:
        status = random.choice(['Paid', 'Pending'])
    
    amount = round(random.uniform(10.0, 500.0), 2)
    
    payment = {
        'payment_id': f'PAY_{i:06d}',
        'user_id': user['user_id'],
        'user_name': user['name'],
        'category': random.choice(CATEGORIES),
        'amount': amount,
        'due_date': due_date.strftime('%Y-%m-%d'),
        'payment_date': payment_date.strftime('%Y-%m-%d'),
        'status': status,
        'late_fee': late_fee,
        'payment_method': random.choice(PAYMENT_METHODS),
        'city': user['city']
    }
    payments.append(payment)

print(f"✅ Generated {len(payments)} payment records")

# Save as CSV
print("\n📁 Saving data files...")
csv_filename = 'payment_data.csv'
with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = payments[0].keys()
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(payments)
print(f"✅ Created {csv_filename} ({len(payments)} rows)")

# Save as JSON
json_filename = 'payment_data.json'
with open(json_filename, 'w', encoding='utf-8') as jsonfile:
    json.dump(payments, jsonfile, indent=2)
print(f"✅ Created {json_filename}")

# Print statistics
print("\n" + "="*60)
print("📊 DATA STATISTICS")
print("="*60)

total_amount = sum(p['amount'] for p in payments)
total_late_fees = sum(p['late_fee'] for p in payments)
late_payments = sum(1 for p in payments if p['late_fee'] > 0)

print(f"\n💰 Financial Summary:")
print(f"   Total Payments: {len(payments):,}")
print(f"   Total Amount: ${total_amount:,.2f}")
print(f"   Total Late Fees: ${total_late_fees:,.2f}")
print(f"   Average Payment: ${total_amount/len(payments):.2f}")

print(f"\n📊 Payment Status:")
status_counts = {}
for p in payments:
    status_counts[p['status']] = status_counts.get(p['status'], 0) + 1
for status, count in sorted(status_counts.items()):
    pct = count / len(payments) * 100
    print(f"   {status}: {count} ({pct:.1f}%)")

print(f"\n⏰ Late Payments:")
print(f"   Count: {late_payments}")
print(f"   Percentage: {late_payments/len(payments)*100:.1f}%")

print(f"\n🏷️ Categories:")
category_counts = {}
for p in payments:
    category_counts[p['category']] = category_counts.get(p['category'], 0) + 1
for category, count in sorted(category_counts.items(), key=lambda x: x[1], reverse=True):
    print(f"   {category}: {count}")

print("\n" + "="*60)
print("✅ DATA GENERATION COMPLETE!")
print("="*60)
print("\n📤 Next Steps:")
print("1. Upload 'payment_data.csv' to Databricks")
print("2. Create table named 'payment_data_raw'")
print("3. Run the ETL pipeline notebook")
print("\n🎉 Ready for Databricks ETL Pipeline!")