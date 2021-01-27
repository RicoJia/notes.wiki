## Simple Design Patterns
### Iterative Macros
- Motivation: when you iterate over a linked list
	```c
	current = current->head; 
	while (current){
		// DO STUFF
		current = current -> next; 
	}
	```
	This is error prone, and not safe. 
- For loop semantics: 
	- The ++i part gets executed last
- Form
	```c
	#define ITERATE_LIST_BEGIN(list_ptr, node_ptr)                              \
	{                                                                           \
		dll_node_t *_node_ptr = NULL;                                           \
		node_ptr = list_ptr->head;                                              \
		for(; node_ptr!= NULL; node_ptr = _node_ptr){                           \
			if(!node_ptr) break;                                                \
			_node_ptr = node_ptr->right;
	#define ITERATE_LIST_END  }}
	```
	Use case
	```c
	ITERATIVE_LIST_BEGIN(stu_ptr, node_ptr){
		data = ...
		sdfasd
	}ITERATIVE_LIST_END
	```
	- why do you need another define? 
		- As can be seen in the use case, without defining another end, text expansion 
		is not gonna work right. So **Always need a dumb iterate macro, and always include 2 macros** 
	- This is all about text substitution. 
- E.g, Binary search tree
	- 
	```c
		tree_node_t *treenodeptr = NULL; 
		ITERATE_BST_BEGIN(tree, treenodeptr){
			//DO_STUFF
		}ITERATE_BST_END
	```
	```c
		#define ITERATE_BST_BEGIN(tree, treenodeptr)	\
		{ treenodeptr = NULL; 
		
	```
