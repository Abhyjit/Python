daily_limit = 2000
Data_Browsing = int(input("Enter browsing data (mb): "))
Video_streaming_data = int(input("Enter video streaming data (mb) :"))
online_class_data = int(input("Enter the online class data(mb): "))

total_data_used = Data_Browsing + Video_streaming_data + online_class_data
Remaining_data = daily_limit - total_data_used

print("Total data Used: ",total_data_used)
print("Remaining Data: ",Remaining_data)
