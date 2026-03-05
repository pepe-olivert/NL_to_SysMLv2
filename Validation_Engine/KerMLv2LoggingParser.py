from Validation_Engine.LoggingParser import LoggingParser
from Validation_Engine.KerMLv2.KerMLv2Lexer import KerMLv2Lexer  
from Validation_Engine.KerMLv2.KerMLv2Parser import KerMLv2Parser 

class KerMLv2LoggingParser(LoggingParser):
    """Parser for validating KerMLv2 specifically"""
    
    def get_lexer_parser_classes(self):
        return KerMLv2Lexer, KerMLv2Parser
