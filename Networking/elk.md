5. ELK
    1. push/pull-architecture: pull architecture uses a broker (a message queue) and server will just pull stuff from it. Push is client -> request
    2. https://pdai.tech/md/db/nosql-es/elasticsearch.html
    3. Hands-on
        - ```bin/elasticsearch-create-enrollment-token --scope kibana``` 
            - it's valid every 30 min
        - Install kibana https://www.elastic.co/guide/en/kibana/current/targz.html
        - elastic server is port 9200, kibana is ```localhost:5601```. Go to this one
        - Log into elastic server, generate a new password: ``` bin/elasticsearch-reset-password -u elastic ```
            - ```elastic, PASSWORD```

    4. Console queries (under dev-tools on the right hand side)
        ```
        GET /_cluster/health    #_means the cluster name, _ is optional. But you can see which nodes are running there

        GET /_cat/nodes?v       #cat is CAT format, human readable. nodes will list all nodes running inside the cluster, v is to make it descriptive

        GET /_cat/indices?v&expand_wildcards=all    # see all indices, including system indices shared with kibana. The ones starting with ```.``` means hidden
        # kibana stores configuration such as dashboard into an index. So when you launch an instance of kibana, that dashboard gets loaded
        ```
    5. Bash query ```curl --cacert config/certs/http_ca.crt -u elastic:TZ_dpNUD+goTGKzQ68h_ -X GET https://localhost:9200```
        - you need to provide cacert certificate; 
        - ```-u```: user + password
        - ```-X GET``` is to get the basic info of the cluster
    6. Query to list all products: ```curl --cacert config/certs/http_ca.crt -u elastic:TZ_dpNUD+goTGKzQ68h_ -X GET  -H "Content-Type:application/json" https://localhost:9200/products/_search -d '{ "query": { "match_all": {} } }'```
        - ```Content-Type:``` how the data is serialized. ```application/json``` is a common one
        - ```products/_search``` is to search in ```products``` index
        - ```-d``` means data, which expects you to submit an exact form format
    7. sharding is done on index level, not on node/cluster level. Because an index can have arbitrary number of documents. Each node has a disk space limit.
        - each shard is an apache lucene
        - allows parallel search across sharding
        - see sharding: ```GET /_cat/indices?v```. pri means primary shards.
        - after ```elastic 7```, there are 1 default shard. Before there were 5, and that causes oversharding on small indicies
        - has split and shrink API
    8. replicas: for fault-tolerance.
        - replicas of shards. Number specified at index creation. 
        - Primary shard + replicas = 1 replica group
        - So store replica on a different node (machine) from the primary shard, but they can be on the same machine for higher throughput
        - Can take snapshots on indices as well

    9. Creat A new index ```PUT /index_name```
        - automatically creates 1 primary, 1 replica. The replica has not been assigned a node yet, so status is yellow (in ```GET /_cat/indices?v```)
        - Can verify that by ```GET /_cat/shards?v```. The primary one has started
        - The kibana shards will automatically add 1 replica once we have > 1 node.
    10. SPin a second node:
        - extract the elastic tar.gz file
        - add this to ```config/jvm.options.d/custom.options``` to **ALL NODES, including the main**
           ```
           -Xms1g
           -Xmx1g
           ``` 
        - run the main node
        - generate a node level token in the **main token shell** : ```./bin/elasticsearch-create-enrollment-token --scope node```
        - go to the second node, change node name in ```config/elasticsearch.yml```, ```node.name```
        - launch the node ```./bin/elasticsearch ----enrollment-token <TOKEN>```
        - Then by ```GET /_cluster/health```, you should see status as green

