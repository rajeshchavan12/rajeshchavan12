import csv
import random

def generate_sample_data(filename='sample_diabetes_data.csv', num_rows=1000):
    fieldnames = ['glucose_level', 'hba1c', 'age', 'bmi', 'has_diabetes']
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for _ in range(num_rows):
            age = random.randint(20, 80)
            bmi = round(random.uniform(18.5, 40.0), 1)

            # Generate correlated glucose and hba1c levels
            if random.random() < 0.3:  # 30% chance of having diabetes
                has_diabetes = 1
                glucose = round(random.uniform(126, 250), 1)
                hba1c = round(random.uniform(6.5, 12.0), 1)
            else:
                has_diabetes = 0
                glucose = round(random.uniform(70, 125), 1)
                hba1c = round(random.uniform(4.0, 6.4), 1)

            writer.writerow({
                'glucose_level': glucose,
                'hba1c': hba1c,
                'age': age,
                'bmi': bmi,
                'has_diabetes': has_diabetes
            })

if __name__ == '__main__':
    generate_sample_data()
    print("Sample data generated successfully.")
