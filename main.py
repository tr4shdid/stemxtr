from SpotiFLAC import SpotiFLAC

def main():  
    def get_track_link():

        while True:
            try:
                url = str(input("Spotify Link: "))
                return url
            
            except ValueError:
                print("Invalid URL")
        #Add to check for valid link

    def get_output_dir():
        return r""
        #if not mentioned make it download to c/usr/downloads and print to terminal

    def download_track():
        url = get_track_link()
        output_dir = get_output_dir()
        SpotiFLAC(url, output_dir)

    download_track()

main()
