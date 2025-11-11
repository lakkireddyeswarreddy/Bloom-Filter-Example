import redis

redis_connection = redis.Redis(host="localhost", port=6379)

# redis_connection.execute_command("BF.RESERVE","my_bloom",0.01,100)

redis_connection.execute_command("BF.ADD","my_bloom", "eswar")
redis_connection.execute_command("BF.ADD","my_bloom", "abhi")
redis_connection.execute_command("BF.ADD","my_bloom", "deeksha")


print(redis_connection.execute_command("BF.EXISTS","my_bloom", "deeksha"))
print(redis_connection.execute_command("BF.EXISTS","my_bloom", "eswar"))
print(redis_connection.execute_command("BF.EXISTS","my_bloom", "mohan"))


