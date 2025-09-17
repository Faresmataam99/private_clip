{
    'name': 'Improvise Theme',
    'summary': '',
    'description': '',
    'category': 'Website/Theme',
    'version': '17.0',
    'depends': ['website', 'website_blog', 'website_event', 'website_sale', 'website_event_sale', 'website_event_track', 'sale_management', 'mass_mailing'],
    'license': 'OEEL-1',
    'data': [

        # Options
        'data/presets.xml', 

        # Fields
        'data/fields.xml', 

        # Images
        'data/images.xml', 

        # Menu
        'data/menu.xml', 

        # Pages
        'data/pages/home.xml',
        'data/pages/about-us.xml',
        #'data/pages/contact-us.xml',
        'data/pages/ecoles-associations.xml',
        'data/pages/ecoles-associations-dossier.xml',
        'data/pages/temoignages.xml',
        'data/pages/communautaire.xml',
        'data/pages/faq.xml',
        
        # Header & Footer
        'views/website_templates.xml',

        # Snippets
        'views/snippets/options.xml',

        # Modules
        'views/website_event_templates.xml',
        'views/website_blog_templates.xml',

    ],
    'assets': {
        'web._assets_primary_variables': [
            'website_improvise/static/src/scss/primary_variables.scss',
        ],
        'web._assets_frontend_helpers': [
            ('prepend', 'website_improvise/static/src/scss/bootstrap_overridden.scss'),
        ],
        'web.assets_frontend': [
            
            # SCSS
            'website_improvise/static/src/scss/_base/helpers.scss',
            'website_improvise/static/src/scss/_base/typography.scss',

            # LAYOUT
            'website_improvise/static/src/scss/_layout/general.scss',
            'website_improvise/static/src/scss/_layout/events.scss',
            'website_improvise/static/src/scss/_layout/blog.scss',
            'website_improvise/static/src/scss/_layout/checkout.scss',
            
            # MODULES
            'website_improvise/static/src/scss/_modules/snippets.scss',

        ],
    },

    # CLOC
    'cloc_exclude': [
        'static/src/scss/bootstrap_overridden.scss',
        'static/src/scss/primary_variables.scss',
        'data/**/*',
    ]
    
}
