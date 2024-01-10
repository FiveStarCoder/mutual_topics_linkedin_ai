import openai
from openai import OpenAI
import json

API_KEY = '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'
client = OpenAI(api_key = API_KEY)
default_temperature = 0.2

class Bot:
    def __init__(self,profile_1,profile_2):

        self.prompt = f'''
        You are provided with two linkedin profiles data. Your task is to completely and carefully understand and find common topics alongwith description that both the persons can mutually discuss based on their profiles data. 
        profile 1 data:
        "{profile_1}"

        profile 2 data:
        "{profile_2}"

        Avoid General topics and be specific in details. 
        Must generate minimum 10 topics.
        Each topic name must consists of minimum 3 words long.
        Avoid extra text and the response must be of list of dictionary items with "common_topic" and "description" as the keys. 
        Also the response must be cleaned having no extra characters.
        The response must be enclosed in between "[" and "]" symbols.
        '''


    def get_completion(self, model="gpt-3.5-turbo-1106", temperature=default_temperature):
        user_messages = [
            {"role": "system", "content": "You are common topics detector from linkedin profiles data"},
            {"role": "user", "content": self.prompt}]

        try:
            
                response = client.chat.completions.create(
                    model=model,
                    messages=user_messages,
                    temperature=temperature
                            )
                result = response.choices[0].message.content


                # return {"message" : result}
                response = {"message" : result}
                # Parse the JSON string into a list of dictionaries
                result = json.loads(response['message'])

                # print(parsed_data,type(parsed_data))
                return result


        #exception handling
        except openai.error.InvalidRequestError as e:
            # result = "Invalid request: " + str(e)
            raise Exception('Invalid Request')

        except openai.error.OpenAIError as e:
            # result = "Authentication error: " + str(e)
            raise Exception('Authentication Error')

        except openai.error.APIConnectionError as e:
            # result = "API connection error: " + str(e)
            raise Exception('API Connection erro')

        except openai.error.RateLimitError as e:
            # result = "Rate limit error: " + str(e)
            raise Exception("Rate Limit Error")

        except Exception as e:
            # result = "An unexpected error occurred: " + str(e)
            raise Exception("An Unexpected Error Occured:\n"+str(e))

        



if __name__ == '__main__':

    profile_1 = '''
    Break words:
    Marketing Specialist | Creative Thinker | Results-Driven

    About/Summary:
    Experienced marketing professional with a passion for creating impactful campaigns that drive brand awareness and engagement. Skilled in strategic planning, content creation, and data analysis. A collaborative team player with a proven track record of delivering results in fast-paced environments.

    Experience:
    Marketing Manager | XYZ Tech Solutions | San Francisco, CA
    Digital Marketing Specialist | ABC Agency | Los Angeles, CA

    Education:
    Bachelor of Arts in Marketing | University of California, Berkeley

    Certifications:
    Google Analytics Certified
    HubSpot Content Marketing Certification

    Skills:
    Digital Marketing
    Social Media Management
    Content Creation
    Data Analysis
    SEO Optimization
    '''

    profile_2 = '''
    Break words:
    Software Engineer | Full Stack Developer | Innovator

    About/Summary:
    Passionate software engineer with a focus on creating efficient and scalable solutions. Experienced in full-stack development, with a keen interest in cutting-edge technologies. A problem solver who enjoys collaborating with cross-functional teams to deliver high-quality software products.

    Experience:
    Senior Software Engineer | Tech Innovations Inc. | Seattle, WA
    Software Developer | Code Wizards LLC | Portland, OR


    Education:
    Bachelor of Science in Computer Science | University of Washington

    Certifications:
    AWS Certified Developer – Associate
    Certified ScrumMaster (CSM)

    Skills:
    Full Stack Development
    JavaScript (Node.js, React)
    Agile Methodologies
    Problem Solving
    Collaboration
    '''
    try:
        bot = Bot(profile_1,profile_2)
        print(bot.get_completion())
    except Exception as e:
        print("Error:\n",str(e))
 

