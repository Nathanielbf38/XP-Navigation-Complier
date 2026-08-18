# *XP-Navigation-Compiler Explained*

The XP-Navigational-Compiler is a command-line tool responsible for generation of a custom dataset based on the X-Plane simulation's navigation reference...and also allows the partial updating of the simulation's airac cycle as well. 

The inspiration for the tool originates from the personal need of solving the classic two birds with one stone problem: 

1. using the airac cycle of the X-Plane simulation's navigation reference as a reference in drafting/generating a flight plan without resorting to using latest airac cycle [avoiding the need of subscribing to the airac cycle supplier such as Navigraph] and to prevent incompatibility due to missing references/mismatched cycle between the flight plan's content and the simulation. 

2. conducting a partial updating of the simulation's cycle based on the latest airac cycle provided by the FAA, targeting the United States and its territories. 


***Disclaimer***: As mentioned above, the tool was created purely out of personal need; the tool may not satisfy any role that is outside of its original purpose and may be useless/irrevelant depending on if the intention is not aligned with the simulation or not. 

#### Tool's features outlining...

- Enables the generating and compiling of a custom dataset based on an entry of grouped coordinates reflecting an enclosed region and its naviagtional elements such as follow: five-lettered identifiers [fixes & waypoints], airports and VOFs. 


- In addition to the first feature, the tool also enable the convential way of plotting and selecting a region for custom dataset generation by providing two interfaces: a visual-assisted interface consisted of an interactive map with a plotting interface and a command-line. 


