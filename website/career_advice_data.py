# Career Advice Data Helper
# This file contains all career advice article data with images, slugs, and full content

def create_slug(title):
    """Convert title to URL-friendly slug"""
    import re
    slug = title.lower()
    slug = re.sub(r'[^\w\s-]', '', slug)
    slug = re.sub(r'[-\s]+', '-', slug)
    return slug.strip('-')

def get_career_advice_data():
    """Returns comprehensive career advice data with images and slugs"""
    
    # Article images mapping
    article_images = {
        'resume': [
            'https://images.unsplash.com/photo-1586281380349-632531db7ed4?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1586281380117-5a60ae2050cc?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1450101499163-c8848c66ca85?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?q=80&w=600&auto=format&fit=crop',
        ],
        'interview': [
            'https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1560472354-b33ff0c44a43?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1521791136064-7986c2920216?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1507679799987-c73779587ccf?q=80&w=600&auto=format&fit=crop',
        ],
        'job-search': [
            'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1499750310107-5fef28a66643?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1522202176988-66273c2fd55f?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1542744173-8e7e53415bb0?q=80&w=600&auto=format&fit=crop',
        ],
        'graduates': [
            'https://images.unsplash.com/photo-1523050854058-8df90110c9f1?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1541339907198-e08756dedf3f?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1524178232363-1fb2b075b655?q=80&w=600&auto=format&fit=crop',
        ],
        'executives': [
            'https://images.unsplash.com/photo-1556761175-b413da4baf72?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1519389950473-47ba0277781c?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1600880292203-757bb62b4baf?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1553877522-43269d4ea984?q=80&w=600&auto=format&fit=crop',
        ],
        'networking': [
            'https://images.unsplash.com/photo-1528605248644-14dd04022da1?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1511632765486-a01980e01a18?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1515187029135-18ee286d815b?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1556761175-5973dc0f32e7?q=80&w=600&auto=format&fit=crop',
        ],
        'workplace': [
            'https://images.unsplash.com/photo-1497032628192-86f99bcd76bc?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1552664730-d307ca884978?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1521737711867-e3b97375f902?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1531482615713-2afd69097998?q=80&w=600&auto=format&fit=crop',
        ],
        'career-development': [
            'https://images.unsplash.com/photo-1516321318423-f06f85e504b3?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1553028826-f4804a6dba3b?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1552664730-d307ca884978?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?q=80&w=600&auto=format&fit=crop',
        ],
        'career-change': [
            'https://images.unsplash.com/photo-1507679799987-c73779587ccf?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1522071820081-009f0129c71c?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1521737604893-d14cc237f11d?q=80&w=600&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1542744095-291d1f67b221?q=80&w=600&auto=format&fit=crop',
        ],
    }
    
    career_data = {
        'featured_articles': [
            {
                'title': '2025 Federal Hiring Trends: What You Need to Know',
                'slug': '2025-federal-hiring-trends-what-you-need-to-know',
                'category': 'Federal Focus',
                'category_class': 'bg-primary text-white',
                'excerpt': 'Discover the latest changes in federal recruitment, new USAJOBS features, and emerging opportunities across government agencies for the upcoming fiscal year.',
                'author': 'Waqar A.',
                'author_title': 'Senior Career Strategist',
                'author_image': 'https://images.unsplash.com/photo-1587403655231-b1734312903f?q=80&w=200&auto=format&fit=crop',
                'image': 'https://images.unsplash.com/photo-1625842152667-60ce724aa95d?q=80&w=800&auto=format&fit=crop',
                'btn_class': 'btn-primary',
                'bg_gradient': 'from-primary-50 to-secondary-100'
            },
            {
                'title': 'Salary Negotiation Mastery: Corporate vs Federal',
                'slug': 'salary-negotiation-mastery-corporate-vs-federal',
                'category': 'Civilian Strategy',
                'category_class': 'bg-secondary text-primary',
                'excerpt': 'Learn the distinct approaches to salary negotiation in corporate environments versus federal positions, including timing, tactics, and realistic expectations.',
                'author': 'Tazeen F.',
                'author_title': 'Compensation Specialist',
                'author_image': 'https://images.unsplash.com/photo-1701100629708-4f5165169d48?q=80&w=200&auto=format&fit=crop',
                'image': 'https://images.unsplash.com/photo-1672917187338-7f81ecac3d3f?q=80&w=800&auto=format&fit=crop',
                'btn_class': 'btn-secondary',
                'bg_gradient': 'from-secondary-50 to-primary-50'
            },
            {
                'title': 'Military to Civilian: Your Complete Transition Guide',
                'slug': 'military-to-civilian-your-complete-transition-guide',
                'category': 'Career Transition',
                'category_class': 'bg-accent text-white',
                'excerpt': 'Navigate the complex transition from military service to civilian careers with proven strategies, resume translation tips, and networking approaches.',
                'author': 'Tazeen F.',
                'author_title': 'Military Transition Specialist',
                'author_image': 'https://images.unsplash.com/photo-1587403655231-b1734312903f',
                'image': 'https://images.unsplash.com/photo-1677594333528-d6aabe2ba9e1?q=80&w=800&auto=format&fit=crop',
                'btn_class': 'btn-accent',
                'bg_gradient': 'from-accent-50 to-secondary-50'
            }
        ],
        'categories': [
            {
                'name': 'Resume & Cover Letter',
                'slug': 'resume',
                'description': 'Expert guidance on crafting compelling resumes and cover letters that get noticed by hiring managers and pass ATS systems.',
                'articles': [
                    {
                        'title': 'How to Make a Resume: Expert Guide with Examples',
                        'slug': 'how-to-make-a-resume-expert-guide-with-examples',
                        'excerpt': 'Master the art of resume writing with our comprehensive guide covering format, content, and optimization strategies.',
                        'image': article_images['resume'][0],
                        'read_time': '8 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 10, 2026'
                    },
                    {
                        'title': 'How to Check if My Resume is ATS-Friendly for Free',
                        'slug': 'how-to-check-if-my-resume-is-ats-friendly-for-free',
                        'excerpt': 'Learn how to ensure your resume passes Applicant Tracking Systems with our free checking methods.',
                        'image': article_images['resume'][1],
                        'read_time': '6 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 8, 2026'
                    },
                    {
                        'title': 'How to Write a Cover Letter (With Examples)',
                        'slug': 'how-to-write-a-cover-letter-with-examples',
                        'excerpt': 'Craft compelling cover letters that get noticed with our step-by-step guide and real examples.',
                        'image': article_images['resume'][2],
                        'read_time': '10 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 5, 2026'
                    },
                    {
                        'title': 'The Best Resume Format to Get Hired',
                        'slug': 'the-best-resume-format-to-get-hired',
                        'excerpt': 'Discover which resume format works best for your career level and industry.',
                        'image': article_images['resume'][3],
                        'read_time': '7 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 3, 2026'
                    }
                ]
            },
            {
                'name': 'Interview',
                'slug': 'interview',
                'description': 'Prepare for success with our interview strategies, common questions, and expert tips for both federal and civilian positions.',
                'articles': [
                    {
                        'title': 'How Long Should a Job Interview Last?',
                        'slug': 'how-long-should-a-job-interview-last',
                        'excerpt': 'Understanding interview duration and what it means for your candidacy.',
                        'image': article_images['interview'][0],
                        'read_time': '5 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 9, 2026'
                    },
                    {
                        'title': 'The Complete List of Essential Interview Questions to Ask',
                        'slug': 'the-complete-list-of-essential-interview-questions-to-ask',
                        'excerpt': 'Impress interviewers with these strategic questions that demonstrate your interest and expertise.',
                        'image': article_images['interview'][1],
                        'read_time': '9 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 7, 2026'
                    },
                    {
                        'title': '7 Signs an Interview Went Well',
                        'slug': '7-signs-an-interview-went-well',
                        'excerpt': 'Learn to read the signals that indicate you\'re a top candidate for the position.',
                        'image': article_images['interview'][2],
                        'read_time': '6 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 4, 2026'
                    },
                    {
                        'title': 'How to Prepare for a Behavioral Interview (Questions + Tips)',
                        'slug': 'how-to-prepare-for-a-behavioral-interview-questions-tips',
                        'excerpt': 'Master the STAR method and ace behavioral interview questions with confidence.',
                        'image': article_images['interview'][3],
                        'read_time': '12 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 1, 2026'
                    }
                ]
            },
            {
                'name': 'Job Search',
                'slug': 'job-search',
                'description': 'Strategic job search techniques to help you find and land your ideal position in today\'s competitive market.',
                'articles': [
                    {
                        'title': 'What Makes an Effective Job Search?',
                        'slug': 'what-makes-an-effective-job-search',
                        'excerpt': 'Strategic approaches to finding and landing your ideal position in today\'s market.',
                        'image': article_images['job-search'][0],
                        'read_time': '8 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 6, 2026'
                    },
                    {
                        'title': '7 Powerful Tips to Stay Motivated in Your Job Search',
                        'slug': '7-powerful-tips-to-stay-motivated-in-your-job-search',
                        'excerpt': 'Maintain momentum and positivity throughout your job search journey.',
                        'image': article_images['job-search'][1],
                        'read_time': '7 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 2, 2026'
                    },
                    {
                        'title': 'Lessons Learned: Job Searching in the Current Job Market',
                        'slug': 'lessons-learned-job-searching-in-the-current-job-market',
                        'excerpt': 'Adapt your strategy to succeed in today\'s competitive employment landscape.',
                        'image': article_images['job-search'][2],
                        'read_time': '10 min read',
                        'author': 'Tazeen F.',
                        'date': 'Jan 30, 2026'
                    },
                    {
                        'title': 'Email Subject Lines for Resume & Job Applications (+Examples)',
                        'slug': 'email-subject-lines-for-resume-job-applications-examples',
                        'excerpt': 'Craft subject lines that get your application opened and read by hiring managers.',
                        'image': article_images['job-search'][3],
                        'read_time': '5 min read',
                        'author': 'Waqar A.',
                        'date': 'Jan 28, 2026'
                    }
                ]
            },
            {
                'name': 'Graduates',
                'slug': 'graduates',
                'description': 'Essential career advice for recent college graduates entering the professional workforce.',
                'articles': [
                    {
                        'title': '10 Best Jobs for Recent College Graduates',
                        'slug': '10-best-jobs-for-recent-college-graduates',
                        'excerpt': 'Top entry-level positions that offer growth potential and competitive compensation.',
                        'image': article_images['graduates'][0],
                        'read_time': '9 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 11, 2026'
                    },
                    {
                        'title': 'Why Do Entry-Level Positions Require Experience? Plus How To Get Around It',
                        'slug': 'why-do-entry-level-positions-require-experience-plus-how-to-get-around-it',
                        'excerpt': 'Navigate the experience paradox and land your first professional role.',
                        'image': article_images['graduates'][1],
                        'read_time': '8 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 9, 2026'
                    },
                    {
                        'title': 'Perfect Resume Guide for Recent College Graduates',
                        'slug': 'perfect-resume-guide-for-recent-college-graduates',
                        'excerpt': 'Build a compelling resume that highlights your potential despite limited experience.',
                        'image': article_images['graduates'][2],
                        'read_time': '11 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 6, 2026'
                    },
                    {
                        'title': 'How Long Should You Stay at Your First Job Out of College?',
                        'slug': 'how-long-should-you-stay-at-your-first-job-out-of-college',
                        'excerpt': 'Strategic timing for your first career move to maximize growth and opportunities.',
                        'image': article_images['graduates'][3],
                        'read_time': '6 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 4, 2026'
                    }
                ]
            },
            {
                'name': 'Executives',
                'slug': 'executives',
                'description': 'Advanced career strategies for senior-level professionals and C-suite executives.',
                'articles': [
                    {
                        'title': 'These 14 Leadership Traits Can Fuel Your Career Success',
                        'slug': 'these-14-leadership-traits-can-fuel-your-career-success',
                        'excerpt': 'Essential leadership qualities that distinguish top executives from the rest.',
                        'image': article_images['executives'][0],
                        'read_time': '10 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 12, 2026'
                    },
                    {
                        'title': '10 Impactful Updates for Your Executive-Level Resume',
                        'slug': '10-impactful-updates-for-your-executive-level-resume',
                        'excerpt': 'Elevate your executive resume with strategic enhancements that command attention.',
                        'image': article_images['executives'][1],
                        'read_time': '12 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 10, 2026'
                    },
                    {
                        'title': 'Executive Interview Strategies That Land Offers',
                        'slug': 'executive-interview-strategies-that-land-offers',
                        'excerpt': 'Advanced interview techniques for senior-level positions and C-suite roles.',
                        'image': article_images['executives'][2],
                        'read_time': '15 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 7, 2026'
                    },
                    {
                        'title': 'Store Manager Job Description: All Key Roles and Duties',
                        'slug': 'store-manager-job-description-all-key-roles-and-duties',
                        'excerpt': 'Comprehensive overview of store manager responsibilities and requirements.',
                        'image': article_images['executives'][3],
                        'read_time': '7 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 5, 2026'
                    }
                ]
            },
            {
                'name': 'Networking',
                'slug': 'networking',
                'description': 'Build meaningful professional connections that accelerate your career growth and open new opportunities.',
                'articles': [
                    {
                        'title': '7 Professional Networking Tips and Tricks for a Successful Job Search',
                        'slug': '7-professional-networking-tips-and-tricks-for-a-successful-job-search',
                        'excerpt': 'Build meaningful professional connections that accelerate your career growth.',
                        'image': article_images['networking'][0],
                        'read_time': '9 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 13, 2026'
                    },
                    {
                        'title': 'The Ultimate Networking Guide for Introverts',
                        'slug': 'the-ultimate-networking-guide-for-introverts',
                        'excerpt': 'Effective networking strategies tailored for introverted professionals.',
                        'image': article_images['networking'][1],
                        'read_time': '11 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 11, 2026'
                    },
                    {
                        'title': '10 Networking Mistakes That Make You Look Unprofessional',
                        'slug': '10-networking-mistakes-that-make-you-look-unprofessional',
                        'excerpt': 'Avoid these common pitfalls that can damage your professional reputation.',
                        'image': article_images['networking'][2],
                        'read_time': '8 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 8, 2026'
                    },
                    {
                        'title': '5 Ways to Network With Your Current Colleagues',
                        'slug': '5-ways-to-network-with-your-current-colleagues',
                        'excerpt': 'Strengthen internal relationships for career advancement opportunities.',
                        'image': article_images['networking'][3],
                        'read_time': '6 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 6, 2026'
                    }
                ]
            },
            {
                'name': 'Workplace',
                'slug': 'workplace',
                'description': 'Navigate workplace dynamics and excel in your current role with proven strategies for professional success.',
                'articles': [
                    {
                        'title': 'Career Success: 10 Tips on How to Be Successful at Work',
                        'slug': 'career-success-10-tips-on-how-to-be-successful-at-work',
                        'excerpt': 'Proven strategies to excel in your current role and advance your career.',
                        'image': article_images['workplace'][0],
                        'read_time': '10 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 14, 2026'
                    },
                    {
                        'title': '10 Steps to Setting and Achieving Goals at Work',
                        'slug': '10-steps-to-setting-and-achieving-goals-at-work',
                        'excerpt': 'Framework for establishing and reaching professional objectives.',
                        'image': article_images['workplace'][1],
                        'read_time': '9 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 12, 2026'
                    },
                    {
                        'title': 'How to Write the Perfect Goodbye Email to Coworkers & Clients',
                        'slug': 'how-to-write-the-perfect-goodbye-email-to-coworkers-clients',
                        'excerpt': 'Leave a positive lasting impression with a well-crafted farewell message.',
                        'image': article_images['workplace'][2],
                        'read_time': '5 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 9, 2026'
                    },
                    {
                        'title': 'How to Contribute to a Positive Workplace',
                        'slug': 'how-to-contribute-to-a-positive-workplace',
                        'excerpt': 'Create a supportive work environment that benefits everyone.',
                        'image': article_images['workplace'][3],
                        'read_time': '7 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 7, 2026'
                    }
                ]
            },
            {
                'name': 'Career Development',
                'slug': 'career-development',
                'description': 'Continuous learning and professional growth strategies to advance your career and achieve your goals.',
                'articles': [
                    {
                        'title': 'How to Be More Productive: 13 Practical Tips That Work',
                        'slug': 'how-to-be-more-productive-13-practical-tips-that-work',
                        'excerpt': 'Boost your efficiency and accomplish more with these proven productivity techniques.',
                        'image': article_images['career-development'][0],
                        'read_time': '11 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 13, 2026'
                    },
                    {
                        'title': 'Want to Get Promoted at Work? Here\'s How to Boost Your Chances of Success',
                        'slug': 'want-to-get-promoted-at-work-heres-how-to-boost-your-chances-of-success',
                        'excerpt': 'Strategic steps to position yourself for advancement in your organization.',
                        'image': article_images['career-development'][1],
                        'read_time': '12 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 11, 2026'
                    },
                    {
                        'title': 'Is Professional Development Essential in the Job Market?',
                        'slug': 'is-professional-development-essential-in-the-job-market',
                        'excerpt': 'Understanding the critical role of continuous learning in career success.',
                        'image': article_images['career-development'][2],
                        'read_time': '8 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 8, 2026'
                    },
                    {
                        'title': 'How Constructive Criticism Can Supercharge Your Job Search and Career',
                        'slug': 'how-constructive-criticism-can-supercharge-your-job-search-and-career',
                        'excerpt': 'Leverage feedback to accelerate your professional growth and success.',
                        'image': article_images['career-development'][3],
                        'read_time': '9 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 5, 2026'
                    }
                ]
            },
            {
                'name': 'Career Change',
                'slug': 'career-change',
                'description': 'Navigate career transitions successfully with expert guidance on changing industries or roles.',
                'articles': [
                    {
                        'title': 'How to Change Careers: Tips for a Successful Transition',
                        'slug': 'how-to-change-careers-tips-for-a-successful-transition',
                        'excerpt': 'Navigate career transitions with confidence using proven strategies and planning.',
                        'image': article_images['career-change'][0],
                        'read_time': '13 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 14, 2026'
                    },
                    {
                        'title': 'Career Switch Considerations: What You Need to Know',
                        'slug': 'career-switch-considerations-what-you-need-to-know',
                        'excerpt': 'Critical factors to evaluate before making a major career change.',
                        'image': article_images['career-change'][1],
                        'read_time': '10 min read',
                        'author': 'Waqar A.',
                        'date': 'Feb 12, 2026'
                    },
                    {
                        'title': 'How Do I Discuss Salary When Changing Careers?',
                        'slug': 'how-do-i-discuss-salary-when-changing-careers',
                        'excerpt': 'Navigate compensation conversations during career transitions effectively.',
                        'image': article_images['career-change'][2],
                        'read_time': '8 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 10, 2026'
                    },
                    {
                        'title': 'The Playbook for a Career Change in Your 30s',
                        'slug': 'the-playbook-for-a-career-change-in-your-30s',
                        'excerpt': 'Strategic approach to mid-career transitions and reinvention.',
                        'image': article_images['career-change'][3],
                        'read_time': '14 min read',
                        'author': 'Tazeen F.',
                        'date': 'Feb 7, 2026'
                    }
                ]
            }
        ]
    }
    
    return career_data
