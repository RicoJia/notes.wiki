#!/bin/bash

#This program compiles rico_application, then the program is run
APP_NAME="./rico_app"
LIB_SRC="./dll"
UTIL_SRC="./dll_util"

gcc -c "${LIB_SRC}.c" -o "${LIB_SRC}.o"
gcc -c "${UTIL_SRC}.c" -o "${UTIL_SRC}.o"
gcc -g -c "${APP_NAME}.c" -o "${APP_NAME}.o"
gcc -g "${APP_NAME}.o" "${UTIL_SRC}.o" "${LIB_SRC}.o" -o "${APP_NAME}" 
eval ${APP_NAME}
rip *.o

