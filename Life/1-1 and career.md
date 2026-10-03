## How To Get There

1. Have an honest assessment of yourself w.r.t your peers

- Your nav and ML are relatively junior.
- Companies could hire junior to cut costs
- The job markets have fears about hyperinflation, but if these concerns are unfounded, tech companies will do better than expected.
  - Then jobs would come back. 70% people could land a job within 3 months after lay-off. So the "high turn over rate" is "kind of" a hoax
- AI/ML is booming. AI Data Scientist, Software Engineer with an AI skillset, Machine learning engineer are all in demand.
- The working from home trend in general is shrinking. Don't expect too much from it

2. Keep Learning, Keep Asking. **Some big companies don’t like spending time sharing knowledge**. Ask to transfer to a different team.

- Company expects loyalty but **gives none in return**. Get ready to be laid off.
- The learning curve is logarithmic, the first 5 yrs is good, then you plateau
- Learning what jobs you don’t want is also cool
- Perception of your work gives true value to your work!
  - Company exec: so much money, your job is to be in meetings.

3. Long Term Items

- **Write a letter to your future self, what do you want to be?**
- Stand on a strategic level sometimes, don't drown yourself in day-to-day operations
- **Use weedends to think about what you can do differently to get closer to your goal**
- **Touch base with your cohorts, and profs**
- Shut off some old thoughts
- **Incrementally working on things you're not familiar with**
- Personal Finances
- HR
- On a company level, see **the storms of the business**, not drawn in complacency.

- Some soft skills about business
	- Talk to your trusted friends about your idea, your idea could sink the entire thing
	- It's common to feel that you don't belong. if you have an incident, blameless postmortems are the way to go. 
	- Time box your research. You can't recover lost time, this is the most serious thing
	- Delibrately celebrate small wins like fixing a bug, a refactor, or unblocking a teammate
	- Keep documenting inline comments, about design decisions
	- Keep being curious, keep building relationships, keep trying things outside your comfort zones, and keep moving despite fear


### First 90 days by Michael Watkins

1. Big Principles

- Don't get into a vicious cycle, you need to build a **virtuous cycle**. In a vicious cycle, you get attacked by other workers, and finally get expelled
- New ppl are unknown, so they have less credibility as ppl from within. Win their credibility!

2. Immediate Things to do

- Get familiar with the organization structure, informal way of communication, Corporate Culture
- Observe how ppl respond, who points fingers, who has a broader view of business, who answers directly, Who are rly competent and who are new as well?  
        - Be alert about: the channels info will flow to ur boss
- **Talk to them about what you're trying to accomplish, not proving what you've achieved**
- Think about solutions, and what you need.  
- Be early about bad news.
- Signal that things are changing, small victories, your early actions will determine how you're perceived.

- Find out what's required for your new role, **What you did previously may not work here!**
- Expectations?
- Learn fast!
- Make a learning plan, prioritize
- **Focus on a couple areas first**.
- **Have a mental transition for the new role**
- **Don't be afraid, you can nail these new skills!**
- Soft Items
- Ask salespeople: **what are customers getting from competitors, not us?**
- Style: work early? Form of communication

### Joel's 12 tests

1. "Zero defects policy": once you shipped the code, it's much harder to track down the bug.
2. Have a schedule
3. Bug database
    - reproduce the bug
4. Test
    - all test strings must have a comment ```assert something // should always ...```
    - Unit test should be most common
    - catch ros: <https://github.com/AIS-Bonn/catch_ros>
    - Must create automated test
    - Xray ticket

### Coding-Specific

1. Your code is not personal, don’t be afraid of the criticism
2. Build a Bug list
3. Allow extra days not just development, but also for testing. Factor in everything.
4. advice for integrating someone else's code: see the data structure (what's included) before you get started

### Diligent Robotics

1. robot autonomy team; learn from manipulation, perception
2. base salary 125000, 3000 shares, option stocks. Full time: health care, dental, vision: blue-cross blue shield. add dependence, Unlimited PTO, 401k.
    - formal letter offer.
    - 05/23/2022
3. Notes:
    1. They're not perfect, params may not be perfect, datasets may not be perfect. Learn to be critical
    2. **BEGINNERS**, don't be too deep and too fine for things that you DO NOT need. When you need it, learn it deep, that's way more efficient than **为了学而学**. Otherwise, DO NOT BLAME yourself for not being able to write the same code and wasting your time going too deep into it.
        - Try run it yourself

4. For starting a new job:
    1. Learn how to deploy code on store, fast.
        - might need to set up github on the robot.
    2. Learn how to debug code (python), etc.
5. TODO items:
    - In daily updates, tell the team who can be unblocked
    - Be that "spark", who opens up an 30% effort and makes a difference.
    - Think about higher-level mgmt, calibration tool, when to do what.
    - Beware of solution bias.
    - Absorb the changes along the way

6. Design Review:
    - Problem background: what is ride mgmt?
    - Existing Solutions
    - High level: what pieces are required? which pieces are simple (boiler-plate), and which ones are not:
        - Work out a structure,
    - Implementation PLan: production-ready -> feature-ready

========================================================================

## Staff Engineer

========================================================================

1. Books
    1. [staff engineer](https://github.com/mgp/book-notes/blob/master/staff-engineer.markdown)

2. What is right for you?
    - What energizes you? This is important because you need to be engaged.
        - I like robots actually doing good things for you. Not particularly fixated on a technology (e.g., detecting X through webcam, or localizing the robot using X and Y sensors.)
    - Tech Lead is a good idea. Tight sense of community. Sometimes your work is not a top company priority.

3. What do Staff Engineers do:
    - write code, coordinate projects, build relationships. But also more about API design, setting directions, not by personal interest, but for business choices.
    - Mentor others
    - Engineering decisions. Unexpected meetings + regular.
    - Explore. We are hill climibing: go to the highest point in your area, keep doing that, hoping that it will work out. Staff engineers are always the one doing that.
    - Some days, you feel like accomplishing nothing ... This is because early in your career, your create -> test -> ship cycle comes fast. But later, your cycle becomes weeks ...
    - You don't have to prove your value so much. But your interest will be different
    - Types
        - tech lead, like jimmy, 1 for 8 engineers, coordinating teams, unblocking them, close to product manager; delegate task, specific technical goals, and might step in to solve problems.
        - architect: domain expert, large company
        - right hand: engineering vp, something like that

4. What life is like feedback loop cycle is longer. Expectations around your impact is growing, time available for work shrinks. **Pace your work to your life**
    - avoid snacking: just focus on low impact, easy work
    - Compensation for this role probably not so different than senior engineers

5. fast growing startups
    - Problem: disk space runs out
    - Should have staff engineers doing the invisible "glue" work.

6. As you continue in your career, expectation on your impact will keep growing. You tried to deprive your other time, but work maintains an aloof indifference to your sacrifice. Rather than rewarding it. [Good read on how to pace yourself](https://lethain.com/forty-year-career/)
    - Pace yourself. For seniors, you need to achieve more in less time
        1. find meaningful work (yes, robotics)
        2. pace yourself, **Let burnout happen later**. Overall quality of your work reflects your mental health. Also, you need to stay in the same environment for a long time to build depth.
        3. So you need long term energy management:
            - How anxious do you feel about work? If work anxiety is constant, maybe it's a good time for vacation
            - **Sustained impact, not spikes**

7. Senior engineer what to avoid
    - Avoid snacking. Keep most of your focus on high-impact items, even though they're large.
    - Avoid preening (bird feather to look nice)
    - What company values and your personal growth. Folks who focus on their energy on appearance rather than your progress? If you can't meet this, you will slip backwards.
    - Avoid chasing the ghost: low-impact, high effort items (you're so familiar with it, but this is not what brings you the most benefit)
        - know the status quo first.
        - Know that success may not get attributed to you.
    - Existential issues: financial

8. People:
    - Serendipity is where you find most interesting opportunities. So be out there, and do it.
    - Join a large company, meet people, and they will spread across the industry.
    - **Compounding values of maintaining a good relationship with coworkers is HUGE**. Long after you stop working together...
        - Advice on difficult situations
        - Investors of a start-up.
    - Learn to leverage experts
    - mentoring: **mentor people that you will work for oneday; Push them harder, treat them better; Interns I mentor**;

9. prestige
    - prestige, unfortunately, is important. FAANG, students from elite schools.
    - **Accumulate each bit of prestige**

10. Management problem:
    - short attention span: have to hear a problem, and make a decision soon. But you haven't
    - At BART we talked about life, we had ppl from range of ages, we really have a "family vibe"
        - Meanwhile, I didn't feel that way from Robot Software
    - Eng Manager:
        - People: diversity: young vs old

## Interview Experiences

1. Torc Robotics
    - The Team/Torc Fit interview will focus on your engineering experience, fit to the organization and which team is best for you. The purpose of this interview is to get a more in-depth overview of your experience, work projects and the technologies/languages you are most comfortable with (example - C++, Linux, etc).
    - This will be a 60 minute panel interview with 2-3 senior members of our team (Engineering Managers, Directors).  scope, fit to the organization, ideal team, and role
    - They will be looking for someone who can speak to the projects they have worked on and the technologies, tools used. Your ability to speak to the technology/tools, project/product (successes, failures, and learning experiences) will be important.
    - Ask clarifying questions, make sure you understand the questions and scope of the problem you are trying to solve.
    - Be collaborative. Use the other resources in the room (interviewers).
    - Humble, Hungry & People Smart. We are not looking for perfection. Focus on what you can solve, be transparent on what you can’t.

- BotCrew (2025/08/26)
  - Solar field. What are the applications? Protect IP; Cable pulling; 100lb cable run, back breaking. Solar company contacted the founder, this robot can pull 5x a human does
  - Utility bill solar; Trump bill affects residential bill; Paid all the way to 2030;
    - Maintain the field is more money making. Cutting grass; lawn mowing;
    - Existing panels;
      - People detection model
      - Founder was in UVC, in Ukraine
    - Swath robotics stole the patent.
  - Semi-Autonomous Vehicle.
  - First guy working on it.
  - Austin TX, eng hub;
  - 2022 3 years; 8 months ago. sold 30 units;
    - How much per unit; RAAS
  - Want to do Ibeam driller. Trade show
    - 10 ibeams
  - Autonomous path planning

========================================================================

## Career

========================================================================
[Story of Polymath Robotics](https://news.ycombinator.com/item?id=32307773)

1. Reinforcement learning:
    - data driven when Boston dynamics engineers are not available. <100hz is slow. For drones, up to 500hz. Radio -> ROS -> GPU is very important.  You simulate action candidates across time horizon at 10hz. That is low level Pytorch model & CUDA optimized.
    - Robotics startups failed because they can't do tasks cheaply
    - Model-based learning allows you to see which pieces are being evaluated?
    - Facebook is using reinforcement learning to mitigate hate speech.
        - Timnit Gebru: AI ethics
        - Reinforcement learning: 4.6M to train GPT3, openAI. Too expensive. Being used in Google datacenters' cooling system. Because 1. we know how to control and how the environment reacts very well. 2. We have a back-up. But it's trained on Reddit corpus
    - Amazon ring security robot: security camera flies through your house. Roomba is simple, but cheap. That's why it's successful. Dishwasher unloading robot is extremely challenging. You might train one robot for one dishwasher, but others?
    - Google deepmind: modular robots. **Why don't we have Robots at home**? Too big of a scale.
    - Ray, Rlib from berkeley: for param tuning.
    - Sensitive to small differences. Mujoco 1.5 vs 2.0, different.

2. Work tips
    - Add gif for evidence, to show that your work is valid
    - How to manage a software project:
        - Have a user on your team, or you become a user.
            - Shrink and rethink about your goals, until you have something useful
        - Have a backlog
            - Client can remove backlog work anytime.
            - Changing ongoing work is a bit of a stretch.
        - Make the actual software
            - Changes a lot! Features will change.
            - So build your stuff incrementally. A sprint of work is good for a review
            - **YOU GOTTA MAKE useful stuff during that sprint**
        - Review and change plans
        - Improve your process
    - Merge dev more frequently to resolve problems
    - If you have related tickets, **design them together, at least before implementation**
        - Lesson Learned: in failure logging ticket, I didn't do a thorough enough design session. I should have thought more about what options I had. (adding params to flexbe states)

- When onboarding a new job:
  - Expectation, onboarding doc
  - Have a 30 min session to introduce yourself. Build Trust.
  - Schedule 1-1 with team members: ask them what they are working on
  - Everybody's growth path? critical feedback?
  - Onboarding peers: problems in the teams, because your boss may not tell you that
  - Try to build some relationships: First year, no exceed?
  - Ask tech leads to draw some flowcharts

  - Start from fixing bugs, and reviews,
  - Use the "I'm new card".
  - Sometimes ppl don't have good comm skills. Explain in one sentence without 3 sentences.
  - Ask others to explain certain things to you

  - Watch previous all-hands
  - Promise something, then deliver it.

  - There's no "good/bad", just "fit/not-fit" for your career goals
  - 在一个行业，you gotta reach a very high level, then once you want to pick it up, it will be easy. If not, 一毛半毛的，很容易退化
  - 现在投入的多，以后更轻松

### When starting your business

1. How to manage a software company:
    - stack health. make a chart, use some rubrics on its style tests, sim.
    - early stage: you need tech, and service. Find big companies
        - Need vision, localization, control
    - big client - data - algorithm - small clients
        - At last, there'd be 3,4 big companies, with small companies for specific scenarios
2. Are there constant new sales? That's how mabu failed.
    - Cory had a hard time finding ppl that he could trust. Letting go of responsibilities, they become bigger

### Houston Robotics Market TODO <https://builtin.com/companies/location/houston/type/robotics-companies>

- [Square Robots](https://www.squarerobots.com/), Underwater Robotics
- [Nauticus Robotics](https://nauticusrobotics.com/careers/) Underwater Robotics
- [Rugged Robotics](https://boards.greenhouse.io/ruggedrobotics) construction robotics
- [Cognitive Space](https://www.cognitivespace.com/career/): aerospace
- [Arix Tech](https://www.arix-tech.com/), might be
- [Coco](https://www.cocodelivery.com/careers), silicon valley

========================================================================

## Career Paths

========================================================================

Deeper perception comes when you revisit a concept after a few weeks. Why? Because you've known the high level ideas, but you forget the lower level details. If you try to walk through the low level details, your memory will be enhanced.

### CEO / CTO Paths

- Frank Wang (Wang Tao): while still a student at the Hong Kong University of Science and Technology (HKUST). He founded DJI in 2006 with the help of his university peers, and by 2018, he became a billionaire as the company's CEO.
  - Early recognition of the potential of drones
- Gary Cohen (CEO of iRobot)
  - Timex Group CEO, consumer product businesses
- Morten Wierod (CEO of ABB Robotics)
  - master’s degree in economics from the University of Aarhus
  - appointed CEO
  - handling large-scale operations and his familiarity with automation technology
- Kim Povlsen (CEO of Universal Robots)
  - a Master’s degree in International Business; the University of Southern Denmark
  - working with several multinational corporations in sales and marketing leadership roles.
- Christoph Schell (CEO of KUKA Robotics)
  - electrical engineering and an MBA from the University of Mannheim.
  - building a career in the industrial robotics field.
  - He has worked at other global technology companies, gaining experience in product management, operations, and leadership.

- GreyOrange
  - CEO: Samay Kohli: some unknown indian unviersities
  - CTO: Akash Gupta: some unknown indian unviersities

- Locus Robotics
  - CEO Rick Faulk: Small univerisity, in 70s. A bunch of board member roles; Supply chain
  - Sean Johnson: Bachelors, but director of software eng. ⭐
    - Became senior eng for 7 years in information software dev, and became senior VP of info systems of Queit Logistics

- Roboteam (israel):
  - Yossi wolf: long term CEO and CTO

- Relay Robotics ⭐
  - Matt Townsend: Bachelors, Senior Lead Software (6 years), Amazon Lab software dev mgr (5 years), VP of eng

#### PHD Candidates

- Robert Playter (CEO of Boston Dynamics): MIT bachelors and phd
  - joined Boston Dynamics in the 1990s when the company was focused on robotics for military applications.
  - He climbed through the ranks, initially working on the technical side, and eventually became CEO in 2017.
- Heico Sandee (CEO of Smart Robotics)
  - PhD in real-time apps in embedded system

### MBA

1. What do you get:
    - Investment banking?
    - MBB consulting, senior manager, director, corporate ladder
        - Northwestern has collaboration with these schools
    - Consulting, boring

### TPM: Technical Product Manager

The role is between product manager and engineers. Planning -> Dependency Management -> Tracking Progress
    - Program Engineer: closer to the engineers.

- Product manager:
  - Pain points
  - measuring success

### Questions

1. What are some of the "big goals" you'd like to achieve in say 10 yrs, 5 yrs, and 2 yrs?
2. Do you have side "fun" projects

### Business Thoughts

- Robotics is cool. But it
  - has high dependency on hardware. Getting it to work with hardware is difficult, expensive, and long way to go?
  - Market share of commercial robotics is not high?
    - I think it's high, for domestic / personal robotcs (TODO: how high in each market)
    - but even with a system like saycan, we don't have proven / reliable technology that does: go to sink, retrieve something.  (TODO: checkout saycan? How does it work?).
    - Therefore, our fields of choices are still specialized, which means limited market share in general. Unless you do those with clear applications & relatively easy implementations, like autonomous driving, auto-lawnmowers, Otherwise, it's difficult to be profitable.
      - Diligent Robotics is one of the "lucky" start up that has a clear application with "proven" way to implement, and potential to grow into a more "generic". Accel robotics, also had a good

- What about buying up accel robotics? The business DOES have a "proven" way to succeed; a potentially large market share; (retail + real estate??)
  - Need to meet with creditors of the business;

- Andrew Stout:
  - 1999 - 2003 bachelors, swarthmore college. UM amherst for masters, and unfinished PhD;
  - Alderbaran: 11-13, pepper; boston studio manager, 2013 - 2016;
  - Anki:
    - Vector: voice controls, characterful reactions; behavior tree viz tools; app integration
    - circadian rhythm; sleep schedule;
    - leaning behavior choices; software architecture design, natural language processing

### Feedback of Project Blackberry

- In general I'm happy to hear the discussion points at the meeting!
  - I think the ambition to become a unicorn is exciting. This sounds like a good goal for a successful start up
  - Project blackberry is ambitious, but a reasonable step towards higher levels of autonomy we try to reach
  - Vivian spent a few slides talking about communication. I think creating a culture of sharing achievements, and trusting others to fix problems together is really key.
  - We have achieved a lot! (doors, elevators are not easy tasks)
  - It's great that we are actively summarizing our learned lessons. In Q1, we learned that:
    - a major feature rollout takes a lot of coordination to interrupt regular services
    - Simple vs complex sites ratio estimation was off originally.
    - Time of day is vastly in our favor
    - Hardware reliability can shift a site's readiness greatly
  - To mitigate cash burn, we introduced project blackberry (establish remote ROC station at hospitals). CRT (Clinical Robot Technician). I think this is a smart move: providing more incentive for people, while reducing our cash burn.

### Coffee Chats

- Peter: Too young for the job; interview for job in columbus. Book Loft: bookstore
- Marcel: amazon robotics; 11 month contract; massachutes; grilling at amazon, warehouse robots at work walkways AMR. Robot arm;
- Alex: chilli's; alex: recycle old system76
  - Drive by wire
  - <https://en.wikipedia.org/wiki/Drive_by_wire>

### Tech Stars Meet

- Michael Popchuk: the host, very familiar with running restaurant costs
- Eric Han: Engineering Manager at Instabase. Senior Engineer, now a manager. Language building app.
- Zhen Song: Siemens Guy in building, senior data scientist;
- Hemesh: Manager, instacart delivery designs; Going thru web bootcamps in 2019, know ruby, react, etc.
- Preston: the paper aggregation & auto-recommendation guy.
- The recommendation system guys:
  - william ? (blond hair mexican)
  - Aaria ? (mongo db Atlas), also got experience in flast, docker, MongoDB
- The immigration paper guys
  - Sujith: UCLA ms in ECE; ADAS
  - Gianmarco: eVoTL, his immigration paper idea is interesting.
  - Ramiro: sales, northwestern kellog
  - Nick Marcatelli: Digital Marketing, SEO
  - Sanjay: 20 years old, programmer, impressive!
- My team
  - Michael
  - Sherry: UX researcher. User Painpoints.

### You Gotta Pick A Team

- Pick your mentors:
  - Nav: Shangzhou -> Matt ->
  - Deep Learning: Nhat? Harjatin? Adam?
  - Meet with them often.

- Pick your team: doing courses alone is comfy, but having a team can help you check your sanity, and a lot more fun. They can provide potentially more creativity. Also, they can join your lifelong network.
- Ask how they would like to tackle the projects:
  - Machine learning: what kind of networks they would use to tackle your intended project,
  - go about finding data sources
  - what tooling they are comfortable with (Colab, AWS)
- Some people do end up quitting.

### Lean Canvas

1. Problem, Solution, Key metrics, unique Value Proposition. Unfair Advantage (can't be easily bought/copied), target segments. Customer Segments (early adopters, be specific about the demographics).
    - unfair advantge: professor, make a name there.
2. Better to be monopoly in a small market, serving the most underserved.
3. Criteria
    - MOST IMPORTANT: DID YOU talk to customers? Are you solving a problem? Have you identified a target market?
    - A mvp or prototype? Show your wireframe;
    - Business plan:
        - How do you plan on making this a success
        - Are you solving a problem?
        - Is your idea unique?
    - Resource: <https://www.techstars.com/communities/startup-weekend/organize-a-startup-weekend/plan-your-event/tools-for-participants>
4. I know you guys sometime cook cultural foods. Tell me how you shop. (OPEN-ENDED QUESTION! )
    - If starting with: How many times in a week do you have trouble finding ingredients from your local grocery store?  People may likely say no
    - If they mention "couldn't find ingredients", How do you get around the problem of not finding the ingredients.
    - Goal: see if this business case is valid.
    - Michaels' Startup spent > $100000 in first year, just because they didn't talk to customers.

### Senthil Chat (2026-04-28)

Senthil is working on: 

- open ego centric slam. Head camera - first person view. mask out the hand. user gets close to a wall. IMU. understudied. 
	- IMU: bias
	- gravity is tightly tracked. Acceleration 
	- motion blur
- Better feature imptovements.


### Senthil Chat (2024-07-19)

- How's life coming along? He didn't like the company, a super early startup. The founder Eason was a far colleague who wanted talents, but senthil didn't know him while he was there. Senthil had 40 interviews, They all had some caltech connections. The company founded by Eason's PhD student. They are familiar with deep learning, foundamental skills. Short interview process.
- Why switching to LLM? He was not passionate about LLM, but he's a founding member, and have more machine learningexperience. He had interviews with metropol, fulfil (josh, James) were working there, and agricultural robotics; Mujin:
  - Nuro: Deep learning object detector
  - Leetcode: almost all every company. Should solve a medium one without big struggle.
- What do you think would be the future of SLAM? Or a relevant money making area?
  - Tractor, lawn mowers are "On/off road autonomy"
  - Early companies don't do a lot of that.
  - SLAM built by ARKit by google; SLAM is tied to sensor calibration: where they are positioned, their properties. As companies mature. Brenna wanted auto-calibration in SLAM (intrinsics, distortion params).
- Now the market has high demand and low demand due to layoffs. 700 within 24 hours for a front end role.
- It's a good idea to take more time, 1 month, see where you want to grow
- Industry findings
  - Tesla asks you to drive 15 mile. It's autocalibration, they already have good camera position estimates, orientation poses. Autocalibration
- Let's start something, or a curriculum.
  - Built visual odometry for Ghost.

## Senthil (Aug 01 2024)

- Building Connections.
  - Senthil Network:
    - Interviews; went to CVPR; SLAM pipelines, within the two companies.
- Math:
  - <https://github.com/senthilpalanisamy/Visual_SLAM_from_scratch>
- Moving forward what to do?
  - Next projects:
    - Breadth vs Depth
      - Stereo Cameras
      - Monocular SLAM
    - ICP vs PnP
      - Backend
      - Different sending modalities
    - G2O: Analytical Gradients
  - Deep Learning
    - Front End: feature matching: matching networking
    - FEature Detection production
    - End 2 End frameworks: how well it works: <https://arxiv.org/pdf/2108.10869>
    - Fuse Multiple views
      - How to eliminate people (HD mapping, they need to remove.)
    - Waymo: 3D Lidar;
      - can fuse with radars, acoustic devices.
    - Iphone has lidar enabled dip?
    - RGBD:
  - Senthil doesn't work with hardware:
  - Math:
    - Eventually you have to go through them.
    - 1h 40 days a day. It doesn't click immediately;

## KJ 1-1
- commanche 28 channel 
	- Which customers are you visiting?
	- INS  + precise the control. 
	- marketing points: rough seas, inexperience/exhaustion. station keeping is disabled?? 
	- look at the divers. what's on the camera
- Customer: 
	- fleet of rov (observation and work class ROV)
		- retrofit some part of their fleet. sell them the license
	- manufacturer, not in software business (ROV)
	- tech enabled services (some aquanaut, most lucrative)
	- leidos, security contracts. How much is an argonaut
		- depends on the customer: is this going to be operated solely by the company or contract them out? what's their software plan?
			- one-off, (more expensive) we have to support: 
			- package deal will be cheaper. 
			- one pain point is: operations

###  KJ 1-1, 2026/08/11
To figure out sensor layout for fiber optic acoustic sensing. This is for "distributed sensing",  a Buzzy area. Basically build a look at look up table, deployed at edge: simulating sensors, tractable. distillation. they have a lot of data. 
- StrangeWorks: convex optimization. post process optimization problem.  Xlab, bird proposed as well. 
- Explore: new sensor simulation techniques, higher fidelity. Strategic relationships with their customers. We could collect data for them. Deep expertise: on a wide variety of modelling approaches, computational chemistry. 
- More deeply modelling areas - wide variety of compute. GPU clusters, traditional HPC, quantum boxes, they are deep into quantum inspired algorithms 

con-ops: concept of operations
fysa: for your situational awareness, action implied. 
encord, weight and biases

- risk register (business planning device). Potential risks: not finding market for toolkitt. Here Prioritization of business can help priotization of dev.
- tetherless surveying: the UI for that. a map view, a time view, an image view. 


========================================================================

## LinkedIn Materials

========================================================================

- Jack Quinn's LinkedIn
I am an algorithm scientist/engineer with nine years of industry experience applying machine learning, computer vision, and deep learning methods to a wide range of real-world problems. During this time I broadened and deepened my technical skills by constantly thinking about what needs to be done to advance the project or company, and then doing it (and quickly learning along the way if needed). Aside from my main focus on algorithm development, this often means: creating software tools, collecting data sets, doing experiments, building prototypes, troubleshooting electronics, optimizing code, debugging, etc. Other times it means keeping up to date on the latest developments in AI and adapting them if it leads to improved performance on a relevant real-life problem. Sometimes it means inventing new methods – I am a co-author on 17 patents (10 granted, 7 pending).

I was one of the key contributors in building autonomous store technology at Accel Robotics. I was one of the first few employees and was involved in all stages from early prototypes all the way to publicly-deployed stores. I also led a collaboration across several teams (hardware, electronics, firmware, cloud, algorithms) to successfully build a product onboarding box.

In addition to my practical experience, I also have a solid foundation from my time working on a PhD in computational physics. Because of this background, I am not afraid to dive deep into the math when needed. I have published 7 papers in academic journals.I am an algorithm scientist/engineer with nine years of industry experience applying machine learning, computer vision, and deep learning methods to a wide range of real-world problems. During this time I broadened and deepened my technical skills by constantly thinking about what needs to be done to advance the project or company, and then doing it (and quickly learning along the way if needed). Aside from my main focus on algorithm development, this often means: creating software tools, collecting data sets, doing experiments, building prototypes, troubleshooting electronics, optimizing code, debugging, etc. Other times it means keeping up to date on the latest developments in AI and adapting them if it leads to improved performance on a relevant real-life problem. Sometimes it means inventing new methods – I am a co-author on 17 patents (10 granted, 7 pending). I was one of the key contributors in building autonomous store technology at Accel Robotics. I was one of the first few employees and was involved in all stages from early prototypes all the way to publicly-deployed stores. I also led a collaboration across several teams (hardware, electronics, firmware, cloud, algorithms) to successfully build a product onboarding box. In addition to my practical experience, I also have a solid foundation from my time working on a PhD in computational physics. Because of this background, I am not afraid to dive deep into the math when needed. I have published 7 papers in academic journals.

- Steve walsh interpreted josh's comments wrong. We are working on it, smile, divert to chuck.
