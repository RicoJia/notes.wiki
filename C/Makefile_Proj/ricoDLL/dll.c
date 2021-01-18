/// \file

#include "dll.h"
#include <stdlib.h>

dll_t* get_new_dll(){
	dll_t* dll_ptr = (dll_t*) malloc(sizeof(dll_t)); 
	dll_ptr -> head = NULL; 
	return dll_ptr;
}

int add_data_to_dll(dll_t*dll, void* app_data){
	//check if pointers are valid
	if (dll == NULL || app_data == NULL) return 1; 

	// make a new node 
	dll_node_t* new_node = (dll_node_t*) malloc(sizeof(dll_node_t));
	new_node ->data = app_data;
	new_node->left = NULL;	
	// add to head of dll, if there's no head yet. 
	if (dll->head == NULL){
		new_node->right = NULL; 
		dll->head = new_node; 
		return 0;
	}
	
	// Else, make the head this new node,and connect the head to the old head. 
	new_node -> right = dll ->head; 
	dll->head->left = new_node; 
	dll->head = new_node; 
	return 0; 
}
