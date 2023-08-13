# Web Development

## HTML: hyper text transfer protocol
- with flask, CSS, JS, html can be loaded with refresh.
- It's a protocol to follow. ```<F12>``` -> network 
    - There's return codes: 301(redirected), 200 is ok
    - IP (192.xxx) vs https://www...(URL, uniform resource locator)
    - HTTPS listens to port 443 by default. 
    - HTML browser is usually written in C++. Builds a tree with nodes in HTML tags
        - This tree is called DOM. Javascript can modify the DOM dynamically

- button: 
  - type

        ```html
        <!-- use email and password as types, so 1password would know -->
        <input type="email" name="email/"> 
        ```

- list: Can use [bootstrap](https://github.com/RicoJia/notes/blob/d07e3ef29c4df1db7dbc328a914b05fb88457713/examples/python_examples/web_devel/website_playground/templates/list_test.html#L11)


- Search Bar hiding & showing:
- Pain points:
    - datalist automatically hides options that do not contain your input string. E.g., if input = "stewed beef", then suggestion "stew beef" is skipped.

- spacing: there will be two lines in the if after rendering
    ```html
    <div>
        {% if true %}
            yay
        {% endif %}
    </div>
    ```
    - but with `-`. you will see this: `<div>yay</div>`
        ```
        <div>
            {%- if true -%}
                yay
            {%- endif -%}
        </div>
        ```
    - Or, in flask: this will keep the indentation, but remove new lines
        ```
        app.jinja_env.lstrip_blocks = True
        app.jinja_env.trim_blocks = True
        ```

- HTMX: allows us to partially update the page instantly
    - Partially refresh the page, only 
        ```
        <script src="https://unpkg.com/htmx.org@1.6.1"></script>
        <form> htmx ..., target = "target"
            <input field>
        <form>

        <display>

        - In python:
            def func():
                return func
        ```
    - We want:
        - If text only: display them. This I'm not sure if htmx will support: because in other cases, we want to reload the page. So, we have "return redirect_url()", which returns a response object.
        - If it were text only return, it will be easier
        - So, it's tricky to just update the page


## css

1. [Fonts](https://www.w3.org/Style/Examples/007/fonts.en.html)

### Conventions

1. double underscore (e.g., `form__button`)is used in BEMs (Block, Element, Modifier) in html and css


========================================================================
## Flask & Jinja
========================================================================

1. ```app.get()```

    ```python
    # equivalent to app.route(, methods=['GET', 'POST'])
    @app.get('/login/')
    ```

2. ```render_template(str_withnewline)``` will render the string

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
3. How to create a form:
    - in html: all inputs under this node will be submitted. This automatically becomes `site.com/something?q=something&another_thing=anotherthing`
        ```html
        <form action="/something">
            <input name="q" type="text"/>
            <input name="another_thing" type="text"/>
            <button type="submit">
        </form>
        ```
    - In Flask, do 
        ```python
        @app.route("/something/")
        def func():
            query = request.args.get("q")
            # This is because in the search bar, you submission is considered an arg.
        ```

### Jinja

- set variable in jinja
- | join filter in jinja
- macros for post processing (if certain items exist, append somethign to it. Good separation)
- Escape. Escape generally means "skip rendering something". 
    ```
    # 1. for main.jinjia2
    # app
    return render_template("main.jinjia2, html_code="<div>hej</div>")
    # main.jinjia2 file, a pipe to escape filter
    {{ html_code | e }}

    # BUT if this is main.html, flask will AUTO-ESCAPE
    so in main.html, 
    {{ html_code }}
    If you want to actually evaluate it,
    {{ html_code | safe }}

    # In main.html, if you
    ```
========================================================================
## Javascript
========================================================================
1. AJAX: asynchronous Javascript and XML
    - Funcitonality:
        -  ```On event, create XMLHttpRequest object and send to server -> Server processes it, create a response back -> Process response using Javascript, update page```
        - Not a launguage, but a built-in XMLHTTPRequest object (to request data from server) + DOM for JavaScript and HTML (Document Object Model). You Can also use JSON / plain text, not just XML.
    - Side notes:
        - DOM represents a page in a tree structure, which is object oriented. Then, a webpage can be manipulated by Javascript. For example:

            ```javascript
            // document is the html page itself in DOM, so js can access.
            const paragraphs = document.getDocumentElementById('paragraphs');
            ```
        - Technically, you can use DOM in python directly as well, though People always use JS for it
2. `document.querySelector(selector_id)`
    - a css selector is used to select an HTML element. Like id, element (like paragraph).


## Basics

1. Cookie: small text with with any detail the server wants;
    - Generated by browser, sent to site next time it visits

        ```mermaid
        flowchart LR
            A(Server creates cookie, <br>with unique identifier)
            -->B(browser)
            -->C(browser send <br>cookie back on request<br>)
            -->D(Get UUID, <br>database)
            ;
        ```

    - User can see the cookie content!
    - Per session, Permanent (before the browser is closed), or after the browser is closed
        - `Flask.session` is dict like object
    - Example

        ```python
        from flask import session
        session.get("email")
        ```
    - If a page takes too long to load: then may flask returns EOF

2. Get VS Post

- Post: Change part of the server
  - When you refresh your page, you actually submits the form
  - has query after ?: ```http://127.0.0.1:5000/?email=sadf%40sdafasdfd```
- Get: Just get the info


## TIL

1. In `kwargs` for the template, always have the user name specified. Though it could be none

2. google oauth requires running on https. 
    - To run flask, one can use 
        ```
        pip install pyopenssl
        openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365
        Go to https://support.google.com/cloud/answer/6158849?hl=en to add the keys
            - Add login callback URL there, too
        flask run --cert=cert.pem --key=key.pem 
        ```

========================================================================
## Syllabus
========================================================================
### stage 1: Recipe Website (Done):
- Flask
- HTML
- CSS
- JavaScript
### Stage 2
- Web Crawler
    - People's linked in updates
    - React front end, node backend
- Regular courses 
    - Node backend? Swagger? Curl API in node?
    - React front end?
    - SQL? Deploy the service on server?
    - JS up & going, JavaScript Good Parts
### Stage 3
- JERJ Robotics 

========================================================================
## Web Scapper
========================================================================
1. Setup
    - nvmrc
    - Cheerio
    - node-fetch
    - typescript
    - ts-node
1. Test set (the dom)
1. Send search request to linkedin
1. Fetch website
    - fetch
    - async vs await
1. Get elements
1. Crawl the links (linked in search page)
1. Ignore seen link
1. Stay on the same page
    1. urlParser.parse
1. absolute vs relative links
1. download content