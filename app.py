from flask import Flask, render_template, request
from bot import Scraper
import os




app = Flask(__name__)
# Enter a secret key
app.config["SECRET_KEY"] = "MyMutualTopicAi-Bangash"



# create routes
@app.route('/mutualtopicai/',methods=['GET','POST'])
def homePage():
    profile_1 = None
    profile_2 = None
    topics_list = None

    if request.method == 'POST':
        # get the cookies file stored in the directory
        # cookies_file = request.files['cookies']
        # get the profiles
        profile_1 = request.form['profile_1']
        profile_2 = request.form['profile_2']

        print("Profile 1 :\t",profile_1)
        print("Profile 2:\t",profile_2)
        # print("Cookies:\t", cookies_file.filename)
        

        # save the cookies in the data folder
        # cookies_file.save('data/' + cookies_file.filename)

        # start the bot scraping
        # scraper = Scraper(cookies = 'data/'+cookies_file.filename,profile_1=profile_1,profile_2=profile_2)
        # result = scraper.startScraper()
        # print("The Results is:\t",result)

        # delete the cookies file
        # file_path = "data/"+cookies_file.filename  # Replace with the actual path to your file

        # try:
        #     os.remove(file_path)
        #     print(f"File '{file_path}' deleted successfully.")
        # except FileNotFoundError:
        #     print(f"File '{file_path}' not found.")
        # except Exception as e:
        #     print(f"An error occurred: {e}")


        # dummy common topics 
        topics_list = [
            {"common_topic": "Cross-functional Collaboration", "description": "Share experiences and insights on effective teamwork across different departments."},
            {"common_topic": "Innovation and Creativity", "description": "Discuss the role of innovation and creative thinking in software development and marketing."},
            {"common_topic": "Agile Methodologies", "description": "Explore how Agile practices contribute to efficiency in software development and marketing projects."},
            {"common_topic": "Data Analysis", "description": "Share perspectives on the importance of data analysis in decision-making within software engineering and marketing."},
            {"common_topic": "Professional Development", "description": "Discuss the impact of certifications and continuous learning on career growth in their respective fields."}
        ]

    


    

        return render_template('index.html',profile_1=profile_1,profile_2=profile_2,response=topics_list)


    return render_template('index.html',profile_1=profile_1,profile_2=profile_2,response=topics_list)


if __name__ == '__main__':
    app.run(debug=True)
