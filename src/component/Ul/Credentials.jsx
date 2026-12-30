import React from "react";

const certifications = [
    { name: "Digital Content Creation", issuer: "NITDA", year: "2025" },
    { name: "Problem Solving", issuer: "NITDA", year: "2025" },
    { name: "Networking Fundamentals", issuer: "Huawei", year: "2024" },
    { name: "Cloud Computing", issuer: "Google", year: "2021" },
    { name: "Certificate of Service", issuer: "NACOS", year: "2021" },
    { name: "Web Design Bootcamp", issuer: "Startup Grind", year: "2020" },
    {
        name: "Diploma in Computer General Applications",
        issuer: "HITI, Jos",
        year: "2013",
    },
];

const Credentials = () => (
    <section
        id="credentials"
        className="bg-white transition-colors duration-300 dark:bg-gray-900"
    >
        <div className="container">
            <div className="mb-10 text-center">
                <p className="mb-3 inline-flex items-center gap-2 rounded-full border border-primaryColor/20 bg-primaryColor/5 px-3 py-1 text-xs font-[700] uppercase tracking-[0.18em] text-primaryColor dark:border-blue-400/30 dark:bg-blue-400/10 dark:text-blue-300">
                    <span className="h-2 w-2 rounded-full bg-primaryColor dark:bg-blue-400" />
                    Research &amp; credentials
                </p>
                <h2 className="mb-4 text-[2rem] font-[800] text-headingColor dark:text-white sm:text-[2.3rem]">
                    Publications &amp; Certifications
                </h2>
                <p className="mx-auto max-w-[620px] text-[16px] font-[500] leading-7 text-smallTextColor dark:text-gray-300">
                    Research contributions and professional learning spanning software,
                    networking, cloud computing, and digital skills.
                </p>
            </div>

            <article
                data-aos="fade-up"
                className="relative mb-8 overflow-hidden rounded-2xl border border-gray-200 bg-gray-50 p-6 shadow-sm dark:border-gray-700 dark:bg-gray-800 sm:p-8"
            >
                <div className="absolute inset-y-0 left-0 w-1 bg-primaryColor dark:bg-blue-400" />
                <div className="flex flex-wrap items-center justify-between gap-3">
                    <span className="inline-flex items-center gap-2 rounded-full bg-emerald-100 px-3 py-1 text-xs font-[700] uppercase tracking-wide text-emerald-800 dark:bg-emerald-400/10 dark:text-emerald-300">
                        <i className="ri-checkbox-circle-line" aria-hidden="true" />
                        Published · February 2026
                    </span>
                    <span className="font-mono text-xs font-[600] text-gray-500 dark:text-gray-400">
                        JOURNAL ARTICLE
                    </span>
                </div>

                <h3 className="mt-5 text-xl font-[800] leading-snug text-headingColor dark:text-white sm:text-2xl">
                    Design and Implementation of a Web-Based Lecture Timetable
                    Scheduling System
                </h3>
                <p className="mt-3 text-sm leading-6 text-gray-600 dark:text-gray-300">
                    Abubakar, S., Dauda, M. K., Musa, M. A., &amp; Muhammad, B. M.
                </p>

                <div className="mt-5 flex flex-col gap-4 border-t border-gray-200 pt-5 dark:border-gray-700 sm:flex-row sm:items-end sm:justify-between">
                    <div>
                        <p className="font-[600] text-headingColor dark:text-gray-100">
                            Journal of Informatics and Web Engineering
                        </p>
                        <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
                            Volume 5, Issue 1 · First Author &amp; Corresponding Author
                        </p>
                    </div>
                    <a
                        href="https://doi.org/10.33093/jiwe.2026.5.1.16"
                        target="_blank"
                        rel="noreferrer"
                        className="inline-flex w-fit items-center gap-2 rounded-lg border border-primaryColor/30 px-4 py-2 text-sm font-[700] text-primaryColor transition-colors hover:bg-primaryColor hover:text-white dark:border-blue-400/40 dark:text-blue-300 dark:hover:bg-blue-500 dark:hover:text-white"
                    >
                        View publication <i className="ri-arrow-right-up-line" aria-hidden="true" />
                    </a>
                </div>
            </article>

            <div>
                <div className="mb-4 flex items-center gap-3">
                    <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-primaryColor/10 text-xl text-primaryColor dark:bg-blue-400/10 dark:text-blue-300">
                        <i className="ri-award-line" aria-hidden="true" />
                    </span>
                    <h3 className="text-xl font-[700] text-headingColor dark:text-white">
                        Certifications
                    </h3>
                </div>

                <ul className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                    {certifications.map((certification) => (
                        <li
                            key={`${certification.name}-${certification.year}`}
                            className="flex min-h-[92px] items-start gap-3 rounded-xl border border-gray-200 bg-white p-4 transition-colors hover:border-primaryColor/40 dark:border-gray-700 dark:bg-gray-800 dark:hover:border-blue-400/50"
                        >
                            <span className="mt-0.5 text-primaryColor dark:text-blue-300">
                                <i className="ri-medal-line" aria-hidden="true" />
                            </span>
                            <span className="min-w-0 flex-1">
                                <span className="block font-[700] leading-snug text-headingColor dark:text-gray-100">
                                    {certification.name}
                                </span>
                                <span className="mt-1 block text-sm text-gray-500 dark:text-gray-400">
                                    {certification.issuer}
                                </span>
                            </span>
                            <span className="font-mono text-xs font-[600] text-gray-500 dark:text-gray-400">
                                {certification.year}
                            </span>
                        </li>
                    ))}
                </ul>
            </div>
        </div>
    </section>
);

export default Credentials;
