Week 1 – Lab 1

This project completes the Week 1 Lab 1 cryptography assignment using a single interactive Python script with menu navigation. The program brute-forces the Caesar ciphertext “Hvs Eiwqy Pfckb Tcl Xiadg Cjsf Hvs Zonm Rcu.” by trying all 26 shifts and recovers the readable plaintext “The Quick Brown Fox Jumps Over The Lazy Dog.”. It then brute-forces the second Caesar ciphertext “mznxpz” to obtain “rescue”, which the assignment states is an anagram of the passphrase; rearranging yields “secure”. Finally, the script decodes the Base64 ciphertext “Jw0KBlIMAEUXHRdFKyoxVRENEgkPEBwCFkQ=” into bytes and XOR-decrypts it using the repeating key “secure”, producing a readable plaintext message. The overall result demonstrates that Caesar ciphers, simple obfuscation (anagram), and short repeating-key XOR are reversible and do not provide real cryptographic security.

Run: python3 lab1_mosidze_allinone.py
