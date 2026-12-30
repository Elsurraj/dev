import React from "react";

const skillGroups = [
    {
        number: "01",
        title: "IT & Systems",
        icon: "ri-computer-line",
        skills: [
            "Microsoft Office Suite",
            "MS Access",
            "ICT Training & Instruction",
            "Computer Networking",
            "Database Management Systems (MySQL)",            
            "Cloud Computing",
            "Digital Literacy",
            "Technical Documentation",
        ],
    },
    {
        number: "02",
        title: "Development",
        icon: "ri-code-s-slash-line",
        skills: [
            "HTML5",
            "CSS3",
            "JavaScript (ES6+)",
            "React.js",
            "React Native",
            "Tailwind CSS",
            "REST APIs",
            "Node.js",
            "Express.js",
            "Python",
            "Java",
            "C++",
            "PHP (Basic)",
        ],
    },
    {
        number: "03",
        title: "Technical Tools and Plartform",
        icon: "ri-tools-line",
        skills: [
            "Git & GitHub", 
            "VS Code",
            "Jupyter NoteBook",
            "phpMyAdmin",
            "XAMPP",
            "PostMan",
            "Canva",
        ],
    },
    {
        number: "04",
        title: "Professional Skills",
        icon: "ri-team-line",
        skills: [
            "Problem Solving",
            "Critical Thinking",
            "Complex Problem Analysist",
            "Time Managemant",
            "Team Collaboration",
            "Communication",
            "Mentorship",
            "Classroom Management",
        ],
    },
];

const Skills = () => (
    <section
        id="skills"
        className="bg-gray-50 dark:bg-gray-950 transition-colors duration-300"
    >
        <div className="container">
            <div className="mb-10 text-center">
                <p className="mb-3 inline-flex items-center gap-2 rounded-full border border-primaryColor/20 bg-primaryColor/5 px-3 py-1 text-xs font-[700] uppercase tracking-[0.18em] text-primaryColor dark:border-blue-400/30 dark:bg-blue-400/10 dark:text-blue-300">
                    <span className="h-2 w-2 rounded-full bg-primaryColor dark:bg-blue-400" />
                    Technical toolkit
                </p>
                <h2 className="mb-4 text-[2rem] font-[800] text-headingColor dark:text-white sm:text-[2.3rem]">
                    Skills &amp; Expertise
                </h2>
                <p className="mx-auto max-w-[620px] text-[16px] font-[500] leading-7 text-smallTextColor dark:text-gray-300">
                    A practical mix of IT knowledge, software development, and people skills
                    built through teaching and hands-on project work.
                </p>
            </div>

            <div className="grid gap-5 md:grid-cols-2">
                {skillGroups.map((group) => (
                    <article
                        key={group.number}
                        data-aos="fade-up"
                        className="rounded-2xl border border-gray-200 bg-white p-6 shadow-sm transition-all duration-300 hover:-translate-y-1 hover:border-primaryColor/40 hover:shadow-lg dark:border-gray-700 dark:bg-gray-900 dark:hover:border-blue-400/50 sm:p-7"
                    >
                        <div className="mb-6 flex items-center justify-between">
                            <div className="flex items-center gap-4">
                                <span className="flex h-12 w-12 items-center justify-center rounded-xl bg-primaryColor/10 text-2xl text-primaryColor dark:bg-blue-400/10 dark:text-blue-300">
                                    <i className={group.icon} aria-hidden="true" />
                                </span>
                                <div>
                                    <p className="mb-1 text-[11px] font-[700] uppercase tracking-[0.18em] text-gray-400 dark:text-gray-500">
                                        Skill set
                                    </p>
                                    <h3 className="text-xl font-[700] text-headingColor dark:text-white">
                                        {group.title}
                                    </h3>
                                </div>
                            </div>
                            <span className="font-mono text-sm font-[600] text-primaryColor/70 dark:text-blue-300/70">
                                / {group.number}
                            </span>
                        </div>

                        <ul className="flex flex-wrap gap-2.5">
                            {group.skills.map((skill) => (
                                <li
                                    key={skill}
                                    className="rounded-lg border border-gray-200 bg-gray-50 px-3 py-2 text-sm font-[600] text-gray-700 dark:border-gray-700 dark:bg-gray-800 dark:text-gray-200"
                                >
                                    {skill}
                                </li>
                            ))}
                        </ul>
                    </article>
                ))}
            </div>
        </div>
    </section>
);

export default Skills;
