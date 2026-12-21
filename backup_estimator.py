
# Digital Storage Batch Analyzer

number_of_files = int(input("Number of files: "))

while number_of_files <= 0:
    print("Number of files must be greater than zero.")
    number_of_files = int(input("Number of files: "))


available_gb = float(input("Available storage (GB): "))

while available_gb <= 0:
    print("Available storage must be positive.")
    available_gb = float(input("Available storage (GB): "))


speed_mbps = float(input("Transfer speed (Mbps): "))

while speed_mbps <= 0:
    print("Transfer speed must be positive.")
    speed_mbps = float(input("Transfer speed (Mbps): "))


total_mb = 0

for file_number in range(1, number_of_files + 1):

    file_mb = float(input("Size of file " + str(file_number) + " (MB): "))

    while file_mb <= 0:
        print("File size must be positive.")
        file_mb = float(input("Re-enter file size (MB): "))

    total_mb = total_mb + file_mb


total_gb = total_mb / 1024

transfer_seconds = (total_mb * 8) / speed_mbps


print("\n----- STORAGE REPORT -----")

print("Total files:", number_of_files)
print("Total size (MB):", total_mb)
print("Total size (GB):", round(total_gb, 2))
print("Transfer time (seconds):", round(transfer_seconds, 2))


if total_gb <= available_gb:

    print("Storage result: FITS")
    print("Remaining GB:", round(available_gb - total_gb, 2))

else:

    print("Storage result: DOES NOT FIT")
    print("Shortfall GB:", round(total_gb - available_gb, 2))
    
    # warn if less than 10% space will be left
free_gb = available_gb - total_gb
if 0 <= free_gb < available_gb * 0.10:
    
    print("Warning: low space")

if transfer_seconds < 60:

    print("Transfer category: short")

elif transfer_seconds <= 600:

    print("Transfer category: moderate")

else:

    print("Transfer category: long")


print("--------------------------")
print("Analysis completed.")
