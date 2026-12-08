# srt-check-ko

Check Korean subtitles locally before importing them back into Premiere Pro.
Python 3.8+, standard library only. No uploads or changes to the source file.

프리미어 프로에서 자막을 UTF-8 SRT로 내보낸 뒤 이 폴더에서 실행하세요.

    python3 check.py example.srt
    python3 check.py "/path/to/내 자막.srt" --cps 15
    python3 -m unittest

예제에서는 두 번째 자막이 앞 자막과 0.1초 겹치며 초당 26자로 표시됩니다.
출력 번호는 파일에 등장하는 블록 순서입니다. 편집기에서 해당 구간을 확인하세요.

기본 경고 기준은 초당 12자로 임의 설정했습니다. 공백과 태그를 제외하고
NFC 정규화한 유니코드 코드 포인트를 셉니다. 이모지는 여러 글자로 계산될 수 있습니다.
번호, 시각(HH:MM:SS,mmm --> HH:MM:SS,mmm), 본문 순서의 표준 블록을
빈 줄로 구분하세요. 위치 지정 확장은 지원하지 않습니다. ORDER가 나오면
시작 시각순으로 정렬한 후 겹침 검사를 다시 실행하세요.

Exit codes: 0 clean, 1 review needed, 2 input or argument error.
For bug reports, include a synthetic SRT sample and the expected result.
