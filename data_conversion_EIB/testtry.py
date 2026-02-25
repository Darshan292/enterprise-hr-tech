from Converting_Data_Create_EIB_Final import creating_eib_files_with_parallel_processing, get_eib_file_name
from pre_validation import get_pre_validation_report
import os
import multiprocessing



if __name__ == "__main__":
    multiprocessing.freeze_support()   # Optional but safe on Windows
    load_list=["Job Profile"]
    master_data_temp_input_dir = r"D:\enterprise-hr-technology\\"
    mapping_file = r"D:\enterprise-hr-technology\EIB Template\Combined_Mapping.xlsx"
    input_file = r"D:\enterprise-hr-technology\PutJobProfile.xlsx"

    
    # eib_files, sheet_name_list=get_eib_file_name(load_list, master_data_temp_input_dir)
    # get_pre_validation_report(cross_validation_input_file, input_file, validation_report_file_name, sheet_name_list)
    creating_eib_files_with_parallel_processing(
        load_list,
        master_data_temp_input_dir,
        mapping_file,
        input_file
    )
    print("Generated the EIB files")