import random
import sys

def subnet_calc():
    try:
        print("\n")
        
        while True:
            ip_address = input("Enter an IP address: ")
            ip_octets = ip_address.split('.')
            if (len(ip_octets) == 4 and
                1 <= int(ip_octets[0]) <= 223 and
                int(ip_octets[0]) != 127 and
                not (int(ip_octets[0]) == 169 and int(ip_octets[1]) == 254) and
                0 <= int(ip_octets[1]) <= 255 and
                0 <= int(ip_octets[2]) <= 255 and
                0 <= int(ip_octets[3]) <= 255):
                break
            else:
                print("\nThe IP address is INVALID! Please retry!\n")
        
        masks = [255, 254, 252, 248, 240, 224, 192, 128, 0]
        # Checking subnet mask validity
        while True:
            subnet_mask = input("Enter a subnet mask: ")
            mask_octets = subnet_mask.split('.')
            
            if (len(mask_octets) == 4 and
                int(mask_octets[0]) == 255 and
                int(mask_octets[1]) in masks and
                int(mask_octets[2]) in masks and
                int(mask_octets[3]) in masks and
                int(mask_octets[0]) >= int(mask_octets[1]) >= int(mask_octets[2]) >= int(mask_octets[3])):
                break
            else:
                print("\nThe subnet mask is INVALID! Please retry!\n")
        
        # Convert mask to binary string
        mask_octets_binary = []
        for octet in mask_octets:
            binary_octet = bin(int(octet)).lstrip('0b')
            mask_octets_binary.append(binary_octet.zfill(8))
        binary_mask = "".join(mask_octets_binary)
        
        no_of_zeros = binary_mask.count("0")
        no_of_ones = 32 - no_of_zeros
        no_of_hosts = abs(2 ** no_of_zeros - 2)
        
        wildcard_octets = []
        for octet in mask_octets:
            wild_octet = 255 - int(octet)
            wildcard_octets.append(str(wild_octet))
        wildcard_mask = ".".join(wildcard_octets)
        
        # Convert IP to binary string
        ip_octets_binary = []
        for octet in ip_octets:
            binary_octet = bin(int(octet)).lstrip('0b')
            ip_octets_binary.append(binary_octet.zfill(8))
        binary_ip = "".join(ip_octets_binary)
        
        network_address_binary = binary_ip[:no_of_ones] + "0" * no_of_zeros
        broadcast_address_binary = binary_ip[:no_of_ones] + "1" * no_of_zeros
        
        # Convert network address binary to decimal
        net_ip_octets = []
        for bit in range(0, 32, 8):
            net_ip_octet = network_address_binary[bit:bit + 8]
            net_ip_octets.append(net_ip_octet)
        net_ip_address = [str(int(octet, 2)) for octet in net_ip_octets]
        network_address = ".".join(net_ip_address)
        
        # Convert broadcast address binary to decimal
        bst_ip_octets = []
        for bit in range(0, 32, 8):
            bst_ip_octet = broadcast_address_binary[bit:bit + 8]
            bst_ip_octets.append(bst_ip_octet)
        bst_ip_address = [str(int(octet, 2)) for octet in bst_ip_octets]
        broadcast_address = ".".join(bst_ip_address)
        
        # Results
        print("\n")
        print("Network address is: %s" % network_address)
        print("Broadcast address is: %s" % broadcast_address)
        print("Number of valid hosts per subnet: %s" % no_of_hosts)
        print("Wildcard mask: %s" % wildcard_mask)
        print("Mask bits: %s" % no_of_ones)
        print("\n")
        
        while True:
            generate = input("Generate random IP address from this Subnet? (y/n): ").lower()
            if generate == "y":
                generated_ip = []
                for index in range(4):
                    net_oct = int(net_ip_address[index])
                    bst_oct = int(bst_ip_address[index])
                    if net_oct == bst_oct:
                        generated_ip.append(str(net_oct))
                    else:
                        generated_ip.append(str(random.randint(net_oct + 1, bst_oct - 1)))  # valid hosts only
                
                random_ip = ".".join(generated_ip)
                print("Random IP address is: %s" % random_ip)
                print("\n")
            else:
                print("Ok, Bye!\n")
                break
    except KeyboardInterrupt:
        print("\nProgram aborted by user. Exiting...\n")
        sys.exit()

subnet_calc()
