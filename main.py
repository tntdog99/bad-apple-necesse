import numpy as np
from decoder import decode
from shitty_convert import test_video_to_ops
import  player


import os
import argparse

parser = argparse.ArgumentParser(
                    prog='Necesse_player',
                    description='you throw a video at it and it macros it into a display in Necesse',
                    )

parser.add_argument('filename')

parser.add_argument('-t', '--twilio_support', action='store_true')

twilio_group = parser.add_argument_group('twilio options (requires --twilio_support)')
twilio_group.add_argument('-s', '--sid')
twilio_group.add_argument('-n', '--number')
twilio_group.add_argument('-N', '--outgoing_number')

args = parser.parse_args()





if args.twilio_support:
    missing = []
    if args.sid is None:
        missing.append('--sid/-s')
    if args.number is None:
        missing.append('--number/-n')
    if args.outgoing_number is None:
        missing.append('--outgoing_number/-N')

    if missing:
        parser.error(
            f"--twilio_support requires: {', '.join(missing)}"
        )
    from collections import defaultdict
    from twilio.rest import Client
    from bad_frame import start_webhook
    account_sid = args.sid
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    client = Client(account_sid, auth_token)
    start_webhook(background=True, public_url="")#enter url here
    player.bad_frame.twilio_support = True
    player.bad_frame.twilio_client = client
    player.bad_frame.twilio_number = args.outgoing_number
    player.bad_frame.user_number = args.number
    
else:
    if args.sid or args.number or args.outgoing_number:
        parser.error(
            "twilio arguments can only be used with --twilio_support"
        )







frames = decode(args.filename) 
abs_frames = decode(args.filename, use_delta=False)
frame_ops_list = test_video_to_ops(frames)

player.send_ops(frame_ops_list, frames=abs_frames)

if args.twilio_support:

    message = client.messages.create(
        from_=args.outgoing_number,
        body=f'ITS DONE!',
        to=args.number
    )