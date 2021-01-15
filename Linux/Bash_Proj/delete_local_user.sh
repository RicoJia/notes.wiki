#!/bin/bash

#deletes a user

usage(){
	echo "Usage: sudo ./delete_local_user.sh NAME"
}

#Make sure running as sudo
if [[ "${UID}" -ne 0 ]]
then 
	usage	
	exit 1
fi

userdel "${1}" 

if [[ "$?" -eq 0 ]]
then
	echo "User ${1} has been successfully deleted"
	exit 0
else
	echo "Failed to delete user ${1}."
	exit 1
fi
