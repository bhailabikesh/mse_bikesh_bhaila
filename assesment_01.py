# Software Bug Tracking System 

# Ask the user a project name
project_name = input("What's the project name? ")

# Ask the bug ID
bug_id = input("Bug Id: ")

# Ask the bug description
bug_description = input("Please provide bug description: ")

# Ask for the bug severity
bug_severity = int(input("Bug Severity (1-5): "))

# Ask the estimated hours required to fix the bugs
estimated_hour_fix = float(input("Estimated hours to fix the bug (in hr): "))

# Ask for the developer's hourly rate
developer_hourly_rate = float(input("Enter developer hourly rate (in $): ) "))

# Ask whether the bug is reproducible
is_bug_reproducible = input("Is the bug reproducible (yes, no): ")

testing_time = 0.25 * estimated_hour_fix
total_time = estimated_hour_fix + testing_time

total_fixing_cost = total_time * developer_hourly_rate

# Comparison
is_critical = bug_severity >= 4
requires_more_time = total_time > 8
requires_more_cost = total_fixing_cost > 1000
is_serious = is_critical and is_bug_reproducible=="yes"


# Bug Report 
print(f""" 
Project name: {project_name},
Bug id: {bug_id},
Bug description: {bug_description},
Bug severity score (1-5): {bug_severity},
Total Cost: ${total_fixing_cost},
Total time: {total_time} hr,
Is Critical: {is_critical},
Requires more than 8 hours: {requires_more_time},
Requires more than $1000 cost: {requires_more_cost},
Is bug serious: {is_serious}
""")
