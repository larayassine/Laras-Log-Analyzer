log_file = open("logs/auth.log", "r")

failed_logins = 0
successful_logins = 0
failed_users = {}
failed_ip= {}
suspicious_ips = []
suspicious_users=[]
threshold =3

for line in log_file:

    if "LOGIN FAILED" in line:
        failed_logins = failed_logins + 1

        parts = line.split()
        username = parts[4].split("=")[1]
        ip = parts[5].split("=")[1]

        if username in failed_users:
            failed_users[username] = failed_users[username] + 1
        else:
            failed_users[username] = 1

        if ip in failed_ip:
            failed_ip[ip] = failed_ip[ip] + 1
        else :
            failed_ip[ip] = 1

for ip in failed_ip:
    if failed_ip[ip] >= threshold:
        suspicious_ips.append(ip)

for user in failed_users:
    if failed_users[user] >= threshold:
        suspicious_users.append(user)

    elif "LOGIN SUCCESS" in line:
        successful_logins = successful_logins + 1

print(failed_users)
print(failed_ip)

for ip in suspicious_ips:
    print("🚨 Suspicious IP detected: " + ip +" - " +  str(failed_ip[ip])+ " failed attempts")

for user in suspicious_users:
    print("🚨 Suspicious user detected: " + user +" - " + str(failed_users[user])+ " failed attempts")


print("number of failed logins " + str(failed_logins))
print("number of successful logins " + str(successful_logins))

log_file.close()