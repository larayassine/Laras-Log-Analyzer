log_file = open("logs/auth.log", "r")

failed_logins = 0
successful_logins = 0
failed_users = {}

for line in log_file:

    if "LOGIN FAILED" in line:
        failed_logins = failed_logins + 1

        parts = line.split()
        username = parts[4].split("=")[1]

        if username in failed_users:
            failed_users[username] = failed_users[username] + 1
        else:
            failed_users[username] = 1

    elif "LOGIN SUCCESS" in line:
        successful_logins = successful_logins + 1

print(failed_users)

print("number of failed logins " + str(failed_logins))
print("number of successful logins " + str(successful_logins))

log_file.close()