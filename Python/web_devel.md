## Jinja & Flask

### Quirks
1. ```render_template(str_withnewline)``` will render the string 
    ```python
    "dsafsd 
    dsfadsf
    "
    ```
    into something like 
    ```html
    <br>                dsafsd
                    
    <br>                dsfadsf
    ```
    So, one way is to make string with new line in to a list, then in html, add ```<br>```
    - In python, ```item.steps = item.steps.split('\n')```
    - in html: 
        ```html
        {% for para in item.steps %}
            {{para}}<br>
        {% endfor %}
        ```
