"""user credentials
Since the app is only hosted in localhost this wont be a problem
"""

USER_CREDENTIALS = {
    "cindy cole": {  # GUEST
        "username": "cindy_cole",
        "password": "password",
        "name": "cindy cole",
        "email": "cindycole@sample.com",
        "about": "Hello All! I'm Cindy Cole, an avid reader who enjoys exploring fresh ideas, heartfelt stories, and creative poetry from talented writers. I'm here to discover inspiring content, engage with the community through thoughtful discussions, and celebrate the creativity that makes every post unique.",
        "role": ["guest"],
    },
    "alwin marwin": {  # Blogger
        "username": "alwin_",
        "password": "password",
        "name": "alwin marwin",
        "email": "alwinmar@sample.com",
        "about": "I'm Alwin Marwin, a passionate blogger who writes about technology, productivity, personal development, and modern digital trends. My goal is to create informative, engaging, and practical content that helps readers learn something new every day.",
        "role": ["blogger"],
    },
    "amara love": {  # POET
        "username": "amaralove",
        "password": "password",
        "name": "amara love",
        "email": "amara_love@sample.com",
        "about": "Hello, I'm Amara Love, a poet who finds inspiration in nature, emotions, hope, and everyday moments. Through my poetry, I aim to connect with readers by expressing feelings that are both deeply personal and universally relatable.",
        "role": ["poet"],
    },
    "arthur king": {  # Blogger and Poet
        "username": "arthur_k",
        "password": "password",
        "name": "arthur king",
        "email": "arthurk@sample.com",
        "about": "I'm Arthur King, a writer who enjoys blending thoughtful blogging with expressive poetry. Whether I'm sharing practical knowledge through articles or capturing emotions through verses, I believe words have the power to inspire, educate, and bring people together.",
        "role": ["blogger", "poet"],
    },
    "rafael watson": {  # Poet
        "username": "rafael_wat",
        "password": "password",
        "name": "rafael watson",
        "email": "rafaelwatson@sample.com",
        "about": "I'm Rafael Watson, a poet inspired by life's quiet moments, meaningful relationships, and the beauty of the natural world. My poems explore themes of love, resilience, dreams, and self-discovery, inviting readers to pause and reflect.",
        "role": ["poet"],
    },
    "Mr Admin": {  # Admin
        "username": "mr.admin_",
        "password": "password",
        "name": "Mr Admin",
        "email": "admin@sample.com",
        "about": "Welcome to our community! I'm the platform administrator, responsible for maintaining a safe, respectful, and engaging environment for everyone. I oversee content moderation, manage platform features, support our writers and readers, and work to ensure the community remains welcoming, creative, and enjoyable for all.",
        "role": ["admin"],
    },
}

ADMIN_NAME = "Mr Admin"
