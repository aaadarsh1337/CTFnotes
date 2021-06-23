# How to use ssh as a backdoor. 

1. Run ```ssh-keygen``` on your attacker machine. You can choose whichever path you want to save the id_rsa. It can also be in the working folder. 
2. Now, copy the id_rsa.pub file contents. 
3. Connect to the target machine
4. Check if a ".ssh" directory exists. If yes, continue with the further steps and if not, create one using the command: ```mkdir .ssh```. Make sure this is in the home directory of the user. Ex. /home/someuser or /root 
5. Now if you have created a new directory, make a file named ```authorized_keys``` in the .ssh folder. If you already see a authorized_keys files, modify the contents and paste in your id_rsa.pub file contents. Save it. You are done. 

-Getting back to the machine:

1. Run this command(if the id_rsa is saved in: /home/your_user/.ssh/id_rsa): ```ssh user@IP```
2. Run this command(if the id_rsa is in a custom directory): ```ssh -i path_to_your_id_rsa_file user@IP```

One of these should log you in without a password. Enjoy!

# Tip: If you are using this for a King Of The Hill competition or even real pentest, you might not want others to mess up with you authorized_keys files. So run the following command on the target machine in the user's home directory:

```sudo chattr -R +ia .ssh```

This will mark the directory as Immutable and Append-Only. Even root user can't change it. If you want, your can use the following command to reset the permissions:

```sudo chattr -R -ia .ssh```

Thanks for reading :)