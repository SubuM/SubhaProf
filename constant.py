import pandas as pd
# import graphviz as graphviz

edu = [['M.C.A.', 'Computer Applications', '2010', 'Bengal Engineering and Science University', '67%'],
        ['B.Sc.', 'Mathematics', '2006', 'University of Calcutta', '47%'],
        ['12th', 'Science', '2002', 'WBBHSE', '75%'],
        ['10th', '-', '2000', 'WBCSE', '80%']]

info = {'name': 'Subhadip Mandal',
        'Brief': 'SAP ABAP Consultant with 9+ years of experience, looking to resolve complex business problems '
                  'using new age offerings from SAP, and harnessing the power of AI; '
                  'Love to learn new things. Right now: python, Machine Learning, Artificial Intelligence, Azure!!',
                  'photo': {'path': 'abc.jpg', 'width': 150},
        'Mobile': '+49 1703716657', 'Email': 'subu3284@gmail.com', 'City': 'Berlin, Germany',
        'edu': pd.DataFrame(edu, columns=['Qualification', 'Stream', 'Year', 'Institute', 'Score']),
        'skills': ['SAP ABAP', 'ABAP on HANA', 'SAP iRPA', 'SAP CAI', 'SAP DataHub', 'SAP BAS', 'SAP APO',
                   'SAP GTS', 'SAP SD', 'IDoc', 'ABAP proxy', 'WebDynpro', 'Unit Testing', 'Analytics with CDS',
                   'Development Lead', 'Innovation Lead', 'Issue Management', 'Production Support'],
        'achievements': ['Client Excellence Award for delivering critical objects and performance tuning at IBM',
                         'Technical Wizard Award by British Petroleum']}

skill_col_size = 5
embed_component = {
    'linkedin': """<script src="https://platform.linkedin.com/badges/js/profile.js" async defer type="text/javascript"></script>
        <div class="badge-base LI-profile-badge" data-locale="en_US" data-size="medium" data-theme="light" 
        data-type="VERTICAL" data-vanity="subhadip-mandal-8b9b6327" data-version="v1">
        <a class="badge-base__link LI-simple-link" 
        href="https://www.linkedin.com/in/subhadip-mandal-8b9b6327/?trk=profile-badge"></a></div>""",
                  }

typ_day = ['Leading Development cycle;\nInvolve in business requirements;\nDeveloping objects from FSD and designing TSD and UTP',
           'Innovation & Business value creation;\nPlanning & Decision making with client process optimization',
           'Simplified Business Process;\nBest practice implementation;\nOwn knowledge upgrade',
           'Learning & Development new technologies (Azure, AI)',
           'Project delivery methodology & planning;\nOn-shore, near-shore, off-shore co-ordination;\nHelping junior resources on tech']