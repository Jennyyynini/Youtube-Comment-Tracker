from googleapiclient.discovery import build
import re


def main():
    """
    Interacts with the user, process input, and display the count of mentions
    of specified names in the comments of a given YouTube video.

    Asks for user input for a list of member names and the full YouTube video URL.
    effects: takes in input
    prints on the console
    """
    members = input("Enter all members' names, separated by comma: ")
    mem_lst = members.split(",")
    mem_lst = [name.strip().capitalize() for name in mem_lst]
    vid_link = input("Enter the youtube video full link: ")
    vid_link = vid_link.strip()
    lst_comments = get_all_comments(vid_link)
    if not lst_comments:
        print("No comments found for this video.")
        return
    lst_counts = []
    for name in mem_lst:
        count = count_mentions(name, lst_comments)
        lst_counts.append(count)
    length = len(mem_lst)
    for i in range(length):
        print(f"{mem_lst[i]} is mentionned {lst_counts[i]} times.")


def extract_youtube_id(url: str) -> str:
    """
    Extracts the video ID from a given YouTube URL.

    Args:
        url (str): The full YouTube video URL.

    Returns:
        str or None: The video ID if the URL is valid, None if the URL is not a valid YouTube video URL.
    """
    pattern = r"(?:https?://)?(?:www\.)?youtube\.com/watch\?v=(?P<link>[A-Za-z0-9_-]+)"
    match = re.search(pattern, url)
    if match:
        link = match.group("link")
        return link
    else:
        return None


def get_all_comments(link: str) -> list[str]:
    """
    Retrieves all comments (including replies) from a given YouTube video using the YouTube Data API v3.

    Args:
        link (str): The full URL of the YouTube video.

    Returns:
        list[str]: A list of all comments (both top-level and replies) from the video.
                   Returns an empty list if no comments are found or the video ID is invalid.
    """
    video_id = extract_youtube_id(link)
    youtube = build(
        "youtube", "v3", developerKey="AIzaSyBIfZdWlpXYOzPW6S8gZmejksYHPnX2TKc"
    )
    comments = []
    next_page_token = None
    while True:
        request = youtube.commentThreads().list(
            part="snippet,replies",
            videoId=video_id,
            maxResults=100,
            pageToken=next_page_token,
        )
        response = request.execute()

        for item in response.get("items", []):
            # Top-level comment
            top_comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
            comments.append(top_comment)

            # Replies to the top-level comment
            replies = item.get("replies", {}).get("comments", [])
            for reply in replies:
                reply_text = reply["snippet"]["textDisplay"]
                comments.append(reply_text)

        next_page_token = response.get("nextPageToken")
        if not next_page_token:
            break

    return comments


def count_mentions(name: str, loc: list[str]) -> int:
    """
    Counts the occurrences of a specific name in a list of comments.

    Args:
        name (str): The name to search for in the comments.
        comments (list[str]): A list of comment texts (strings).

    Returns:
        int: The count of how many times the name appears in the comments.
    """
    count = 0
    for i in loc:
        if name.lower() in i.lower():
            count += 1
    return count


if __name__ == "__main__":
    main()
