## story: report broken sidewalk with frustration
* greet
  - utter_greet
* report_broken_sidewalk
  - action_start_empathy
* express_frustration
  - action_validate_emotion
* provide_location
  - utter_ask_description
* provide_description
  - action_log_report
  - utter_report_logged
* thank
  - utter_thank
  - utter_goodbye

## story: report blocked ramp angry
* greet
  - utter_greet
* report_blocked_ramp
  - action_start_empathy
* express_anger
  - action_validate_emotion
  - utter_ask_location
* provide_location
  - action_log_report
  - utter_report_logged
* goodbye
  - utter_goodbye

## story: report broken sidewalk worried
* report_broken_sidewalk
  - action_start_empathy
* express_worry
  - action_validate_emotion
  - utter_ask_location
* provide_location
  - utter_ask_description
* provide_description
  - action_log_report
  - utter_report_logged
* goodbye
  - utter_goodbye

## story: report clear path
* greet
  - utter_greet
* report_clear_path
  - action_log_report
  - utter_report_logged
* goodbye
  - utter_goodbye

## story: direct report no greeting
* report_broken_sidewalk
  - action_start_empathy
* provide_location
  - utter_ask_description
* provide_description
  - action_log_report
  - utter_report_logged

## story: frustrated repeat reporter
* report_blocked_ramp
  - action_start_empathy
* express_frustration
  - action_validate_emotion
* express_frustration
  - action_validate_emotion
  - utter_ask_location
* provide_location
  - action_log_report
  - utter_report_logged
* thank
  - utter_thank
