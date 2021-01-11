#!/bin/bash

#case
case ${1} in 
  start)
	  echo 'starting'
	  ;;
  stop)
	  echo 'stop'
	  ;;
  status|--statu*)
	  echo 'show status'
	  ;;
  *) 
	  echo "Supply a valid option pls" >&2	#>&2 is to send stuff to STDERR
#	  exit 1
	  ;;
esac	


function log(){
	if [[ "${GLOBAL_VERBOSE}" = 'true' ]]
	then
		echo "global GLOBAL_VERBOSE is true: ${@}"
	else
		local DUMMY_VAR="${1}"
		shift
		echo "GLOBAL_VERBOSE is false, 1st var: ${DUMMY_VAR}, 2nd var: ${2}"
	fi
}



readonly GLOBAL_VERBOSE='false'	#many ppl do it this way
log 'heh'


backup_files(){
	FILE=${1}
	if [[ -f ${FILE} ]]
	then
		local BACKUP_FILE="/var/tmp/$(basename ${FILE}).$(date +%F%N)" #use basename, and date %F%N to get the current date
		echo "${FILE} exists, now let's back it up in ${BACKUP_FILE}"
		cp -p ${FILE} ${BACKUP_FILE}
		rm ${BACKUP_FILE}
	else
		echo "${FILE} does not exist"
		return 1
	fi
} 

backup_files "${0}"
backup_files "/non-exists"

echo "getopt demo"
PASSWORD_LEN=48
while getopts 'vl:s' OPTION	#getopts are used more often, '' is optional, h: means argument is following. OPTION will store the current option, a built-in OPTARG will store the argument. Also, use a while loop to parse all arguments.  
do 
	case ${OPTION} in
		v)
			echo "VERBOSE"
			;;
		l)
			PASSWORD_LEN=${OPTARG}
			echo "now length is ${PASSWORD_LEN}"
			;;
		s)
			echo "SPECIAL CHAR"
			;;
		?)	#? is for one single character. 
			echo "Please supply valid options" >&2	#send this to STDERR
			exit 1
			;;
	esac
done 

echo "Arithmatic demo"
NUM1=4.0/5.0
function float_eval(){
	local FLOAT="$(echo "scale=2; $*" | bc -q 2>/dev/null)"
	echo ${FLOAT}
	return 0	#bash return can only work with int return codes
}
res=$(float_eval $NUM1)
echo "the result is ${res}"
