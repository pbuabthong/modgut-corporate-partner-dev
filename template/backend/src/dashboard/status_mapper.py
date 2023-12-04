modgut_status_dict = {
    'Received to Lab': 'Received to Lab',
    'Extracted DNA': 'Extracted DNA',
    'GSC: Poor Quali': 'GSC: Poor DNA Quality',
    'GSC: Poor Amp': 'GSC: Poor DNA Amplification',
    'GSC: Poor Seq': 'GSC: Poor DNA Sequencing',
    'Sequenced': 'Sequenced',
    'Downloaded Manifest': 'Downloaded Manifest/Analyze Microbiome',
    'Request Re-sequencing': 'Request Re-sequencing',
    'Request Re-preparation': 'Request Re-preparation',
    'Scientist Review Pending': 'MG-Scientist Review Pending',
    'Doctor Review Pending': 'MG-Doctor Review Pending',
    'Head Review Pending': 'Head Review Pending',
    'Need Doctor to Revise': 'Need Doctor to Revise',

    'Not Show Report': 'Not Show Successful Report',                # Successful
    'Successful Report': 'Successful Report',                       # Successful
    'Show Report & To See Doc': 'Show Report & To See Doctor',      # Successful
    'Scheduled to See Doc': 'Scheduled to See Doctor',              # Successful
    'Closed and Saw Doc': 'Closed and Saw Doctor',                  # Successful

    'Need Scientist to Revise': 'Need Scientist to Revise',
    'Ack MSci: Poor Quali': 'Acknowledged by Modgut Scientist: Poor DNA Quality',
    'Ack MSci: Poor Amp': 'Acknowledged by Modgut Scientist: Poor DNA Amplification',
    'Ack MSci: Poor Seq': 'Acknowledged by Modgut Scientist: Poor DNA Sequencing',
    'Inf MOff: Poor Quali': 'Inform Modgut Office: Poor DNA Quality',
    'Inf MOff: Poor Amp': 'Inform Modgut Office: Poor DNA Amplification',
    'Inf MOff: Poor Seq': 'Inform Modgut Office: Poor DNA Sequencing',
    'Ack MOff: Poor Quali': 'Acknowledged by Modgut Office: Poor DNA Quality',
    'Ack MOff: Poor Amp': 'Acknowledged by Modgut Office: Poor DNA Amplification',
    'Ack MOff: Poor Seq': 'Acknowledged by Modgut Office: Poor DNA Sequencing',
    'CF: New Offer & Inf Clt': 'Make New Offer and Inform Client to Collect New Sample',
    'CF: Paid & Plc Order': 'Receive Payment and Place Replacement Order',

    'CF: Closed w Unsuccess': 'Closed with Unsuccessful Service',   # Closed

    'PF: Inf Clt to Col Samp': 'Inform Client to Collect New Sample',
    'PF: Plc Replc Order': 'Place Replacement Order',
    'Create Replcement': 'Create Replacement',

    'Closed w Send Replc': 'Closed with Sending Replacement',       # Closed
    'Closed with Refund': 'Closed with Refund',                     # Closed

    'Lost by GSC': 'Lost by GSC',
    'Ack MSci: Lost by GSC': 'Acknowledged by Modgut Scientist: Lost by GSC',
    'Inf MOff: Lost by GSC': 'Inform Modgut Office: Lost by GSC',
    'Ack MOff: Lost by GSC': 'Acknowledged by Modgut Office: Lost by GSC',
    'Ack GSC: Re-prep': 'Acknowledged by GSC: Request Re-preparation',
    'Ack GSC: Re-seq': 'Acknowledged by GSC: Request Re-sequencing',
    'Ack Doc: Need to Revise': 'Acknowledged by Doctor: Need Doctor to Revise',
    'Ack MSci: Need to Revise': 'Acknowledged by Modgut Scientist: Need Scientist to Revise',

    'Canceled': 'Canceled'                                          # Closed
}

modgut_status_number = {
    'Received to Lab':          1,
    'Extracted DNA':            2,
    'GSC: Poor Quali':          3,
    'GSC: Poor Amp':            5,
    'GSC: Poor Seq':            7,
    'Sequenced':                9,
    'Downloaded Manifest':      10,
    'Request Re-sequencing':    6,
    'Request Re-preparation':   5.21,
    'Scientist Review Pending': 11,
    'Doctor Review Pending':    12,
    'Head Review Pending':      14.1,
    'Need Doctor to Revise':    15,
    'Not Show Report':          17,
    'Successful Report':        21,
    'Show Report & To See Doc': 18,
    'Scheduled to See Doc':     19,
    'Closed and Saw Doc':       20,
    'Need Scientist to Revise': 13,
    'Ack MSci: Poor Quali':     3.1,
    'Ack MSci: Poor Amp':       5.1,
    'Ack MSci: Poor Seq':       7.1,
    'Inf MOff: Poor Quali':     3.2,
    'Inf MOff: Poor Amp':       5.22,
    'Inf MOff: Poor Seq':       7.21,
    'Ack MOff: Poor Quali':     3.3,
    'Ack MOff: Poor Amp':       5.221,
    'Ack MOff: Poor Seq':       7.211,
    'CF: New Offer & Inf Clt':  3.41,
    'CF: Paid & Plc Order':     3.411,
    'CF: Closed w Unsuccess':   3.412,
    'PF: Inf Clt to Col Samp':  3.42,
    'PF: Plc Replc Order':      3.421,
    'Create Replcement':        3.422,
    'Closed w Send Replc':      3.4111,
    'Closed with Refund':       8.21,
    'Lost by GSC':              8,
    'Ack MSci: Lost by GSC':    8.1,
    'Inf MOff: Lost by GSC':    8.2,
    'Ack MOff: Lost by GSC':    8.3,
    'Ack GSC: Re-prep':         4.1,
    'Ack GSC: Re-seq':          6.1,
    'Ack Doc: Need to Revise':  16,
    'Ack MSci: Need to Revise': 14,
    'Canceled':                 22
}

success_n_closed = {
    'Not Show Report': 'Successful',            # Successful
    'Successful Report': 'Successful',          # Successful
    'Show Report & To See Doc': 'Successful',   # Successful
    'Scheduled to See Doc': 'Successful',       # Successful
    'Closed and Saw Doc': 'Successful',         # Successful

    'CF: Closed w Unsuccess': 'Closed',     # Closed
    'Closed w Send Replc': 'Closed',        # Closed
    'Closed with Refund': 'Closed',         # Closed
    'Canceled': 'Closed'                    # Closed
}